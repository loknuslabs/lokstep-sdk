import { useCallback, useState } from "react";
import type { PortalModule, PortalPayment } from "@loknuslabs/lokstep-sdk";
import { Box, Paper, Stack, Typography } from "@mui/material";

import type { Account } from "../account";
import { day, money } from "../format";
import { Loaded, PAGE_SIZE, Pages } from "../Loaded";
import { useRequest } from "../useRequest";
import { CheckoutNotice } from "./CheckoutNotice";
import { TestMark } from "./TestMark";

export function PaymentsPage({ account, licenses }: { account: Account; licenses?: string }) {
  const [page, setPage] = useState(1);
  const payments = useRequest(
    account,
    useCallback((portal: PortalModule) => portal.payments({ page, pageSize: PAGE_SIZE }), [page]),
  );
  return (
    <Stack spacing={2}>
      <CheckoutNotice account={account} licenses={licenses} onPaid={payments.refresh}>
        <Typography component="h1" variant="h4">
          Payments
        </Typography>
      </CheckoutNotice>
      <Loaded request={payments} what="your payments">
        {({ count, results }) => (
          <>
            {count === 0 && <Typography>You don&apos;t have any payments yet.</Typography>}
            <Stack component="ul" spacing={2} sx={{ m: 0, p: 0, listStyle: "none" }}>
              {results.map((payment) => (
                <Payment key={payment.id} payment={payment} />
              ))}
            </Stack>
            <Pages count={count} page={page} onChange={setPage} />
          </>
        )}
      </Loaded>
    </Stack>
  );
}

function Payment({ payment }: { payment: PortalPayment }) {
  return (
    <Paper component="li" variant="outlined" sx={{ p: 2 }}>
      <Stack direction="row" useFlexGap spacing={2} sx={{ justifyContent: "space-between", flexWrap: "wrap" }}>
        <Box sx={{ minWidth: 0 }}>
          <Stack direction="row" useFlexGap spacing={1} sx={{ alignItems: "center", flexWrap: "wrap" }}>
            <Typography sx={{ overflowWrap: "anywhere" }}>{payment.product_name || "License"}</Typography>
            <TestMark of={payment} />
          </Stack>
          <Typography variant="body2" color="textSecondary">
            {day(payment.timestamp)}
          </Typography>
        </Box>
        <Box sx={{ textAlign: "right" }}>
          <Typography>{money(payment.amount, payment.currency)}</Typography>
          <Typography variant="body2" color="textSecondary">
            {statusOf(payment)}
          </Typography>
        </Box>
      </Stack>
    </Paper>
  );
}

function statusOf({ payment_status, refund_amount, refund_timestamp, currency }: PortalPayment): string {
  if (payment_status === "completed") return "Paid";
  const when = refund_timestamp ? ` on ${day(refund_timestamp)}` : "";
  if (payment_status === "refunded") return `Refunded${when}`;
  return refund_amount ? `${money(refund_amount, currency)} refunded${when}` : `Partly refunded${when}`;
}
