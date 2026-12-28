import { useEffect, useState, type ReactNode } from "react";
import { LokSTEPError, type PortalCheckout } from "@loknuslabs/lokstep-sdk";
import { Alert, Button, Link } from "@mui/material";
import { Link as RouterLink, useSearchParams } from "react-router";

import type { Account } from "../account";
import { Loading } from "../Loaded";
import { View } from "../View";

/** How often to ask while a payment is being confirmed, and for how long. */
const PAUSE = 3_000;
const PATIENCE = 60_000;

type Outcome = PortalCheckout["status"] | "unknown" | "unreachable";

interface CheckoutNoticeProps {
  account: Account;
  /** The licenses page, when it is another page than this one. */
  licenses?: string;
  onPaid: () => void;
  /** Called when there is no payment, or none any more. */
  onUnpaid?: () => void;
  /** The heading of the page. It takes the keyboard focus over when the notice is closed. */
  children: ReactNode;
}

/** A page's heading, and under it how a purchase ended, on the page that the payment page sends the customer back to. */
export function CheckoutNotice({ children, ...props }: CheckoutNoticeProps) {
  const [query, setQuery] = useSearchParams();
  const [closed, setClosed] = useState(false);
  const id = query.get("checkout");
  const close = () => {
    setClosed(true);
    setQuery(
      (before) => {
        before.delete("checkout");
        before.delete("canceled");
        return before;
      },
      { replace: true },
    );
  };
  return (
    <>
      <View replaced={closed && !id}>{children}</View>
      {id && <Purchase key={id} id={id} canceled={query.get("canceled") === "1"} onClose={close} {...props} />}
    </>
  );
}

interface PurchaseProps extends Omit<CheckoutNoticeProps, "children"> {
  id: string;
  canceled: boolean;
  onClose: () => void;
}

function Purchase({ account, id, canceled, licenses, onPaid, onUnpaid, onClose }: PurchaseProps) {
  const [outcome, setOutcome] = useState<Outcome>();
  const [round, setRound] = useState(1);

  useEffect(() => {
    let current = true;
    let timer: ReturnType<typeof setTimeout> | undefined;
    const end = Date.now() + PATIENCE;
    const ask = async () => {
      const answer = await outcomeOf(account, id);
      if (!current) return;
      const undecided = answer === "unreachable" || (answer === "open" && !canceled);
      if (undecided && Date.now() + PAUSE <= end) {
        timer = setTimeout(() => void ask(), PAUSE);
        return;
      }
      setOutcome(answer);
      if (answer === "paid") onPaid();
      else if (answer !== "open" && answer !== "unreachable") onUnpaid?.();
    };
    void ask();
    return () => {
      current = false;
      clearTimeout(timer);
    };
  }, [account, id, canceled, onPaid, onUnpaid, round]);

  const askAgain = (
    <Button
      color="inherit"
      size="small"
      onClick={() => {
        setOutcome(undefined);
        setRound(round + 1);
      }}
    >
      Check again
    </Button>
  );

  // One live region for all of it, so a screen reader hears the change.
  return (
    <div role="status">
      <View key={outcome ?? "asking"} replaced={round > 1}>
        {message()}
      </View>
    </div>
  );

  function message() {
    switch (outcome) {
      case undefined:
        return <Loading>{canceled ? "Checking your payment…" : "Confirming your payment…"}</Loading>;
      case "paid":
        return (
          <Alert severity="success" role="presentation" onClose={onClose}>
            Thank you. Your payment is confirmed and your license is ready.{" "}
            {licenses && (
              <Link component={RouterLink} to={licenses} color="inherit">
                See your license
              </Link>
            )}
          </Alert>
        );
      case "refunded":
        return (
          <Alert severity="info" role="presentation" onClose={onClose}>
            This payment was refunded.
          </Alert>
        );
      case "expired":
        return (
          <Alert severity="info" role="presentation" onClose={onClose}>
            This purchase ended without a payment. You weren&apos;t charged.
          </Alert>
        );
      case "unknown":
        return (
          <Alert severity="warning" role="presentation" onClose={onClose}>
            We can&apos;t find this purchase in your account. Check that you signed in with the account you bought with.
          </Alert>
        );
      case "open":
        return canceled ? (
          <Alert severity="info" role="presentation" onClose={onClose}>
            You left the payment page. We haven&apos;t received a payment.
          </Alert>
        ) : (
          <Alert severity="info" role="presentation" action={askAgain}>
            Your payment isn&apos;t confirmed yet. That can take a few minutes. You don&apos;t need to pay again.
          </Alert>
        );
      case "unreachable":
        return (
          <Alert severity="error" role="presentation" action={askAgain}>
            We couldn&apos;t check your payment. You don&apos;t need to pay again.
          </Alert>
        );
    }
  }
}

async function outcomeOf(account: Account, id: string): Promise<Outcome> {
  try {
    return (await account.request((portal) => portal.checkout(id))).status;
  } catch (error) {
    return error instanceof LokSTEPError && error.status === 404 ? "unknown" : "unreachable";
  }
}
