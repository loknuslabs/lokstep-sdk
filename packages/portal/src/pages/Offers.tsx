import { useEffect, useState, type ReactNode } from "react";
import { LokSTEPError, type PortalBeta, type PortalShop } from "@loknuslabs/lokstep-sdk";
import { Alert, Button, Paper, Stack, Typography } from "@mui/material";

import type { Account } from "../account";
import { stripeAmount } from "../format";
import { useAction } from "../useRequest";
import { View } from "../View";

interface OffersProps {
  account: Account;
  beta: PortalBeta;
  shop: PortalShop;
  /** Whether they have a license that works. */
  hasLicense: boolean;
  /** False while a payment of theirs is being looked up. */
  canPay: boolean;
  /** The page of the portal that the customer comes back to after paying. */
  checkoutPage: string;
  /** Called when the customer's licenses and what they can do about them have changed. */
  onChange: () => void;
  onTermsRequired: () => void;
}

/** The ways to get a license: joining the beta and buying one. */
export function Offers(props: OffersProps) {
  const { account, beta, shop, hasLicense, canPay, checkoutPage, onChange, onTermsRequired } = props;
  const [acted, setActed] = useState(false);
  const [refused, setRefused] = useState<string>();
  const canBuy = shop.can_buy && canPay && !refused;
  const about = aboutBeta(beta, hasLicense, canBuy, shop.can_buy);
  const joined = () => {
    setActed(true);
    setRefused(undefined);
    onChange();
  };
  // The server knows of a license or a payment that this page doesn't show yet.
  const refuse = (reason: string) => {
    setRefused(reason);
    onChange();
  };
  if (!about && !shop.can_buy && !refused) {
    return hasLicense || !canPay ? null : <Typography>There&apos;s no beta to join and nothing to buy at the moment.</Typography>;
  }
  return (
    <Stack spacing={2}>
      {about && (
        <Offer title={beta.name || "Beta"}>
          {/* Joining takes the button away, so the new text takes over from it. */}
          <View key={about} replaced={acted}>
            <Typography>{about}</Typography>
          </View>
          {beta.can_join && (
            <JoinButton account={account} joined={beta.joined} onJoined={joined} onTermsRequired={onTermsRequired} />
          )}
        </Offer>
      )}
      {refused && (
        <View replaced>
          <Alert severity="info">{refused}</Alert>
        </View>
      )}
      {canBuy &&
        shop.products.map((product) => (
          <Offer key={product.id} title={product.name}>
            {product.description && <Typography>{product.description}</Typography>}
            <BuyButton
              account={account}
              checkoutPage={checkoutPage}
              onRefused={refuse}
              onTermsRequired={onTermsRequired}
            >
              {`Buy for ${stripeAmount(product.unit_amount, product.currency)}`}
            </BuyButton>
          </Offer>
        ))}
    </Stack>
  );
}

/** What to say about the beta. Nothing, when it is no use to this customer. */
function aboutBeta(beta: PortalBeta, hasLicense: boolean, canBuy: boolean, isForSale: boolean): string | undefined {
  if (beta.status === "none") return undefined;
  if (beta.joined) {
    if (beta.can_join) return "You're in this beta, but you don't have your license yet.";
    if (beta.needs_payment && canBuy) return "You're in this beta. Buy your license to use it.";
    if (beta.status === "paused") return "You're in this beta. It's paused at the moment.";
    return beta.needs_payment && !isForSale
      ? "You're in this beta. You need a license to use it, but it isn't for sale at the moment."
      : "You're in this beta.";
  }
  if (beta.can_join) {
    if (beta.needs_payment) return "You can join this beta. After that you buy your license.";
    return hasLicense ? "You can join this beta." : "You can join this beta. Your license comes with it.";
  }
  if (hasLicense) return undefined;
  switch (beta.status) {
    case "full":
      return "This beta is full. Nobody else can join until a place opens.";
    case "closed":
      return "This beta is by invitation only. If you have an invitation, use the link in that email.";
    case "paused":
      return "This beta is paused and doesn't take anyone at the moment.";
    default:
      return "You can't join this beta. Contact support if you think that's a mistake.";
  }
}

function Offer({ title, children }: { title: string; children: ReactNode }) {
  return (
    <Paper component="section" variant="outlined" sx={{ p: 2 }}>
      <Stack spacing={1.5} sx={{ alignItems: "flex-start" }}>
        <Typography component="h2" variant="h6" sx={{ overflowWrap: "anywhere" }}>
          {title}
        </Typography>
        {children}
      </Stack>
    </Paper>
  );
}

interface JoinButtonProps {
  account: Account;
  joined: boolean;
  onJoined: () => void;
  onTermsRequired: () => void;
}

function JoinButton({ account, joined, onJoined, onTermsRequired }: JoinButtonProps) {
  const join = useAction(async () => {
    await account.request((portal) => portal.joinBeta());
    onJoined();
  }, onTermsRequired);
  return (
    <>
      <Button variant="contained" onClick={() => void join.run()}>
        {join.busy ? "One moment…" : joined ? "Get your license" : "Join the beta"}
      </Button>
      {join.error && <Alert severity="error">{join.error}</Alert>}
    </>
  );
}

interface BuyButtonProps {
  account: Account;
  checkoutPage: string;
  onRefused: (reason: string) => void;
  onTermsRequired: () => void;
  children: string;
}

function BuyButton({ account, checkoutPage, onRefused, onTermsRequired, children }: BuyButtonProps) {
  const [leaving, setLeaving] = useState(false);
  const buy = useAction(async () => {
    const returnUrl = account.addressOf(checkoutPage);
    try {
      const { checkout_url } = await account.request((portal) => portal.startCheckout({ returnUrl }));
      setLeaving(true);
      location.assign(checkout_url);
    } catch (error) {
      if (!(error instanceof LokSTEPError && error.status === 409)) throw error;
      onRefused(error.message);
    }
  }, onTermsRequired);

  useEffect(() => {
    // The Back button can bring this page back as it was when it left.
    const returned = () => setLeaving(false);
    window.addEventListener("pageshow", returned);
    return () => window.removeEventListener("pageshow", returned);
  }, []);

  return (
    <>
      <Button variant="contained" onClick={() => !leaving && void buy.run()}>
        {buy.busy || leaving ? "Opening the payment page…" : children}
      </Button>
      {buy.error && <Alert severity="error">{buy.error}</Alert>}
    </>
  );
}
