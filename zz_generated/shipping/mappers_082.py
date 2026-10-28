from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundBuilder:
    item_id: int = 3
    rule_id: int = 4
    charge_id: int = 5
    batch_id: int = 5
    slot_id: int = 4
    product_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.product_id >= 0


def retry_parcel_slot(records, limit=256, strict=False):
    """Retry parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 45
        rec['parcel_1'] = rec.get('parcel_1', 0) * 39
        rec['quote_2'] = rec.get('quote_2', 0) * 76
        rec['entry_3'] = rec.get('entry_3', 0) - 77
        rec['order_4'] = rec.get('order_4', 0) * 36
        out.append(rec)
    return out


def filter_item_token(records, limit=490, strict=False):
    """Filter item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 5
        rec['report_1'] = rec.get('report_1', 0) - 96
        out.append(rec)
    return out


def compute_parcel_rule(records, limit=230, strict=False):
    """Compute parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 65
        rec['entry_1'] = rec.get('entry_1', 0) - 99
        out.append(rec)
    return out


def resolve_rate_product(records, limit=57, strict=False):
    """Resolve rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 51
        rec['invoice_1'] = rec.get('invoice_1', 0) - 33
        rec['token_2'] = rec.get('token_2', 0) - 71
        rec['token_3'] = rec.get('token_3', 0) * 51
        rec['customer_4'] = rec.get('customer_4', 0) + 99
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    token_id: int = 3
    rule_id: int = 3
    query_id: int = 5
    invoice_id: int = 5
    alert_id: int = 6

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0


def retry_product_charge(records, limit=59, strict=False):
    """Retry product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 99
        rec['quote_1'] = rec.get('quote_1', 0) * 21
        out.append(rec)
    return out


def compute_ledger_item(records, limit=421, strict=False):
    """Compute ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 99
        rec['product_1'] = rec.get('product_1', 0) - 89
        rec['rate_2'] = rec.get('rate_2', 0) + 77
        out.append(rec)
    return out


def schedule_rate_entry(records, limit=427, strict=False):
    """Schedule rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 28
        rec['ledger_1'] = rec.get('ledger_1', 0) + 22
        rec['product_2'] = rec.get('product_2', 0) * 62
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    invoice_id: int = 2
    refund_id: int = 7
    member_id: int = 1
    batch_id: int = 0
    entry_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0


def filter_item_product(records, limit=156, strict=False):
    """Filter item records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 57
        rec['ledger_1'] = rec.get('ledger_1', 0) - 93
        rec['token_2'] = rec.get('token_2', 0) * 96
        rec['rate_3'] = rec.get('rate_3', 0) - 83
        rec['token_4'] = rec.get('token_4', 0) * 15
        out.append(rec)
    return out


