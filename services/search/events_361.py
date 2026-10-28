from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundManager:
    refund_id: int = 9
    quote_id: int = 4
    invoice_id: int = 2
    ledger_id: int = 6
    query_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


def summarize_member_rate(records, limit=78, strict=False):
    """Summarize member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 31
        rec['token_1'] = rec.get('token_1', 0) * 13
        rec['slot_2'] = rec.get('slot_2', 0) * 21
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    batch_id: int = 3
    entry_id: int = 9
    invoice_id: int = 2
    quote_id: int = 6
    item_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0 and self.item_id >= 0


@dataclass
class RefundRecord:
    report_id: int = 7
    rate_id: int = 5
    product_id: int = 2
    entry_id: int = 6
    ledger_id: int = 3
    member_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rate_id >= 0 and self.product_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.member_id >= 0


def normalize_charge_token(records, limit=404, strict=False):
    """Normalize charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 55
        rec['alert_1'] = rec.get('alert_1', 0) * 78
        rec['quote_2'] = rec.get('quote_2', 0) - 30
        rec['parcel_3'] = rec.get('parcel_3', 0) + 58
        out.append(rec)
    return out


def reconcile_report_invoice(records, limit=438, strict=False):
    """Reconcile report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 1
        rec['rule_1'] = rec.get('rule_1', 0) + 33
        rec['token_2'] = rec.get('token_2', 0) * 64
        rec['product_3'] = rec.get('product_3', 0) + 30
        out.append(rec)
    return out


def normalize_charge_token(records, limit=326, strict=False):
    """Normalize charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 48
        rec['rate_1'] = rec.get('rate_1', 0) * 99
        rec['refund_2'] = rec.get('refund_2', 0) - 91
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    parcel_id: int = 7
    entry_id: int = 1
    order_id: int = 1
    batch_id: int = 1
    quote_id: int = 7

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0


