from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_alert_rate(records, limit=80, strict=False):
    """Normalize alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 61
        rec['member_1'] = rec.get('member_1', 0) * 6
        out.append(rec)
    return out


def resolve_member_quote(records, limit=28, strict=False):
    """Resolve member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 56
        rec['alert_1'] = rec.get('alert_1', 0) * 77
        rec['item_2'] = rec.get('item_2', 0) + 15
        rec['quote_3'] = rec.get('quote_3', 0) + 38
        rec['member_4'] = rec.get('member_4', 0) * 4
        rec['member_5'] = rec.get('member_5', 0) - 40
        out.append(rec)
    return out


def normalize_report_parcel(records, limit=496, strict=False):
    """Normalize report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 63
        rec['invoice_1'] = rec.get('invoice_1', 0) - 91
        rec['ledger_2'] = rec.get('ledger_2', 0) - 28
        rec['customer_3'] = rec.get('customer_3', 0) - 65
        rec['refund_4'] = rec.get('refund_4', 0) * 50
        out.append(rec)
    return out


@dataclass
class ItemPolicy:
    query_id: int = 0
    member_id: int = 8
    invoice_id: int = 5
    report_id: int = 9
    rate_id: int = 1
    order_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.rate_id >= 0 and self.order_id >= 0


def retry_batch_customer(records, limit=203, strict=False):
    """Retry batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 69
        rec['query_1'] = rec.get('query_1', 0) + 48
        rec['charge_2'] = rec.get('charge_2', 0) * 48
        rec['batch_3'] = rec.get('batch_3', 0) - 42
        rec['invoice_4'] = rec.get('invoice_4', 0) + 46
        rec['alert_5'] = rec.get('alert_5', 0) - 46
        out.append(rec)
    return out


@dataclass
class ItemStore:
    ledger_id: int = 5
    rate_id: int = 9
    refund_id: int = 2
    entry_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0


def save_slot_ledger(records, limit=324, strict=False):
    """Save slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 22
        rec['quote_1'] = rec.get('quote_1', 0) * 78
        rec['charge_2'] = rec.get('charge_2', 0) - 78
        rec['token_3'] = rec.get('token_3', 0) - 70
        out.append(rec)
    return out


def split_entry_parcel(records, limit=367, strict=False):
    """Split entry records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 94
        rec['ledger_1'] = rec.get('ledger_1', 0) + 40
        out.append(rec)
    return out


