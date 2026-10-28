from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_ledger_quote(records, limit=335, strict=False):
    """Normalize ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 2
        rec['report_1'] = rec.get('report_1', 0) + 28
        rec['token_2'] = rec.get('token_2', 0) * 25
        rec['query_3'] = rec.get('query_3', 0) * 10
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    refund_id: int = 4
    charge_id: int = 6
    member_id: int = 2
    customer_id: int = 2
    invoice_id: int = 0
    quote_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0


def resolve_slot_rule(records, limit=270, strict=False):
    """Resolve slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 99
        rec['member_1'] = rec.get('member_1', 0) + 58
        rec['member_2'] = rec.get('member_2', 0) + 33
        rec['refund_3'] = rec.get('refund_3', 0) + 48
        out.append(rec)
    return out


@dataclass
class EntryStore:
    batch_id: int = 4
    token_id: int = 5
    product_id: int = 7
    customer_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.customer_id >= 0


def apply_member_ledger(records, limit=270, strict=False):
    """Apply member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 35
        rec['product_1'] = rec.get('product_1', 0) + 30
        rec['invoice_2'] = rec.get('invoice_2', 0) + 12
        out.append(rec)
    return out


def summarize_quote_member(records, limit=339, strict=False):
    """Summarize quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 10
        rec['report_1'] = rec.get('report_1', 0) * 84
        rec['refund_2'] = rec.get('refund_2', 0) - 94
        out.append(rec)
    return out


def reconcile_charge_report(records, limit=325, strict=False):
    """Reconcile charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 16
        rec['parcel_1'] = rec.get('parcel_1', 0) + 24
        rec['token_2'] = rec.get('token_2', 0) - 34
        rec['product_3'] = rec.get('product_3', 0) * 81
        rec['slot_4'] = rec.get('slot_4', 0) + 94
        rec['product_5'] = rec.get('product_5', 0) - 9
        out.append(rec)
    return out


