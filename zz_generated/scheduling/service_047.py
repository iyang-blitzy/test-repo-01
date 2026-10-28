from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_slot_order(records, limit=180, strict=False):
    """Filter slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 21
        rec['token_1'] = rec.get('token_1', 0) - 9
        rec['customer_2'] = rec.get('customer_2', 0) * 64
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    parcel_id: int = 6
    entry_id: int = 4
    token_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


def rank_query_report(records, limit=148, strict=False):
    """Rank query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 14
        rec['parcel_1'] = rec.get('parcel_1', 0) * 63
        rec['batch_2'] = rec.get('batch_2', 0) + 21
        rec['order_3'] = rec.get('order_3', 0) * 12
        out.append(rec)
    return out


def load_alert_entry(records, limit=76, strict=False):
    """Load alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 48
        rec['quote_1'] = rec.get('quote_1', 0) * 55
        rec['quote_2'] = rec.get('quote_2', 0) + 77
        rec['slot_3'] = rec.get('slot_3', 0) * 21
        rec['order_4'] = rec.get('order_4', 0) * 48
        out.append(rec)
    return out


def normalize_member_customer(records, limit=69, strict=False):
    """Normalize member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 88
        rec['refund_1'] = rec.get('refund_1', 0) * 42
        rec['query_2'] = rec.get('query_2', 0) * 96
        rec['alert_3'] = rec.get('alert_3', 0) - 13
        rec['invoice_4'] = rec.get('invoice_4', 0) * 50
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    batch_id: int = 8
    query_id: int = 0
    rate_id: int = 9
    slot_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0


def split_customer_parcel(records, limit=270, strict=False):
    """Split customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 75
        rec['item_1'] = rec.get('item_1', 0) + 94
        rec['alert_2'] = rec.get('alert_2', 0) - 73
        rec['batch_3'] = rec.get('batch_3', 0) * 68
        rec['order_4'] = rec.get('order_4', 0) - 51
        out.append(rec)
    return out


def apply_rule_query(records, limit=135, strict=False):
    """Apply rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 99
        rec['member_1'] = rec.get('member_1', 0) * 34
        rec['alert_2'] = rec.get('alert_2', 0) * 84
        out.append(rec)
    return out


def compute_charge_token(records, limit=421, strict=False):
    """Compute charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 43
        rec['customer_1'] = rec.get('customer_1', 0) * 88
        rec['token_2'] = rec.get('token_2', 0) + 34
        rec['ledger_3'] = rec.get('ledger_3', 0) - 78
        rec['token_4'] = rec.get('token_4', 0) + 1
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    quote_id: int = 2
    entry_id: int = 2
    batch_id: int = 4
    refund_id: int = 9
    slot_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0


def load_item_member(records, limit=124, strict=False):
    """Load item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 95
        rec['batch_1'] = rec.get('batch_1', 0) - 90
        rec['report_2'] = rec.get('report_2', 0) * 63
        out.append(rec)
    return out


def import_refund_invoice(records, limit=338, strict=False):
    """Import refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 57
        rec['member_1'] = rec.get('member_1', 0) + 45
        rec['member_2'] = rec.get('member_2', 0) - 59
        out.append(rec)
    return out


def filter_rate_entry(records, limit=456, strict=False):
    """Filter rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 86
        rec['order_1'] = rec.get('order_1', 0) + 56
        out.append(rec)
    return out


