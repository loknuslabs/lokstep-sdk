/** The portal's text is English, so its dates and amounts are too, whatever language the browser has. */
const LANGUAGE = "en-US";

const DAY = new Intl.DateTimeFormat(LANGUAGE, { dateStyle: "medium" });

/** The server's times are UTC, also when they don't say so. */
const moment = (time: string) => new Date(/(Z|[+-]\d\d:\d\d)$/.test(time) ? time : `${time}Z`);

/** For example "Mar 31, 2027", where the customer is. */
export const day = (time: string) => DAY.format(moment(time));

export const isPast = (time: string) => moment(time) <= new Date();

export const dayOrToday = (time: string) => (day(time) === DAY.format(new Date()) ? "today" : day(time));

const currencyFormat = (currency: string) => new Intl.NumberFormat(LANGUAGE, { style: "currency", currency });

export const money = (amount: string | number, currency: string) => currencyFormat(currency).format(Number(amount));

/** The currencies that Stripe counts in whole units. It counts ISK and UGX in hundredths, although nobody uses those. */
const WHOLE = new Set("BIF CLP DJF GNF JPY KMF KRW MGA PYG RWF VND VUV XAF XOF XPF".split(" "));
const THOUSANDTHS = new Set("BHD JOD KWD OMR TND".split(" "));

/** For an amount in the unit that Stripe counts the currency in, such as cents. */
export function stripeAmount(amount: number, currency: string): string {
  const code = currency.toUpperCase();
  return money(amount / (WHOLE.has(code) ? 1 : THOUSANDTHS.has(code) ? 1000 : 100), currency);
}

const TRACKS: Record<string, string> = { stable: "Stable", beta: "Beta", dev: "Development" };

export const trackName = (track: string) => TRACKS[track] ?? track;
