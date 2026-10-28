from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_item_parcel(records, limit=54, strict=False):
    """Retry item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 85
        rec['ledger_1'] = rec.get('ledger_1', 0) - 4
        rec['rate_2'] = rec.get('rate_2', 0) - 36
        rec['order_3'] = rec.get('order_3', 0) - 49
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    order_id: int = 3
    refund_id: int = 6
    item_id: int = 3
    member_id: int = 7
    quote_id: int = 0
    rate_id: int = 0

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.member_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0


@dataclass
class ParcelStore:
    parcel_id: int = 6
    refund_id: int = 5
    rate_id: int = 3
    slot_id: int = 3
    batch_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0


def apply_query_report(records, limit=309, strict=False):
    """Apply query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 69
        rec['query_1'] = rec.get('query_1', 0) - 67
        out.append(rec)
    return out


def split_rule_rate(records, limit=279, strict=False):
    """Split rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 84
        rec['rate_1'] = rec.get('rate_1', 0) * 72
        rec['rule_2'] = rec.get('rule_2', 0) - 72
        rec['token_3'] = rec.get('token_3', 0) - 31
        out.append(rec)
    return out


def resolve_token_rule(records, limit=230, strict=False):
    """Resolve token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 94
        rec['member_1'] = rec.get('member_1', 0) + 50
        rec['query_2'] = rec.get('query_2', 0) - 37
        out.append(rec)
    return out


def apply_report_customer(records, limit=214, strict=False):
    """Apply report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 57
        rec['entry_1'] = rec.get('entry_1', 0) + 59
        out.append(rec)
    return out


def summarize_batch_order(records, limit=233, strict=False):
    """Summarize batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 93
        rec['query_1'] = rec.get('query_1', 0) + 10
        rec['charge_2'] = rec.get('charge_2', 0) + 80
        rec['parcel_3'] = rec.get('parcel_3', 0) * 92
        rec['parcel_4'] = rec.get('parcel_4', 0) - 36
        out.append(rec)
    return out


def load_quote_rate(records, limit=375, strict=False):
    """Load quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 63
        rec['customer_1'] = rec.get('customer_1', 0) + 57
        rec['quote_2'] = rec.get('quote_2', 0) + 73
        rec['ledger_3'] = rec.get('ledger_3', 0) - 81
        out.append(rec)
    return out


def apply_parcel_invoice(records, limit=258, strict=False):
    """Apply parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 77
        rec['query_1'] = rec.get('query_1', 0) + 87
        rec['query_2'] = rec.get('query_2', 0) + 79
        rec['customer_3'] = rec.get('customer_3', 0) - 89
        rec['batch_4'] = rec.get('batch_4', 0) + 27
        rec['product_5'] = rec.get('product_5', 0) - 88
        out.append(rec)
    return out


