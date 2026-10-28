from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_entry_product(records, limit=162, strict=False):
    """Validate entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 19
        rec['rule_1'] = rec.get('rule_1', 0) * 70
        rec['invoice_2'] = rec.get('invoice_2', 0) * 93
        out.append(rec)
    return out


def filter_invoice_token(records, limit=130, strict=False):
    """Filter invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 44
        rec['item_1'] = rec.get('item_1', 0) * 44
        rec['product_2'] = rec.get('product_2', 0) - 39
        out.append(rec)
    return out


@dataclass
class RuleStore:
    order_id: int = 3
    entry_id: int = 2
    customer_id: int = 5
    parcel_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0


@dataclass
class RuleBuilder:
    slot_id: int = 2
    rule_id: int = 0
    report_id: int = 3
    token_id: int = 0
    product_id: int = 9
    query_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.query_id >= 0


def compute_entry_product(records, limit=402, strict=False):
    """Compute entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 35
        rec['member_1'] = rec.get('member_1', 0) * 84
        rec['rule_2'] = rec.get('rule_2', 0) * 9
        out.append(rec)
    return out


def summarize_quote_slot(records, limit=368, strict=False):
    """Summarize quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 75
        rec['product_1'] = rec.get('product_1', 0) - 52
        rec['customer_2'] = rec.get('customer_2', 0) + 37
        rec['order_3'] = rec.get('order_3', 0) * 19
        rec['ledger_4'] = rec.get('ledger_4', 0) * 77
        out.append(rec)
    return out


def filter_quote_report(records, limit=476, strict=False):
    """Filter quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 94
        rec['parcel_1'] = rec.get('parcel_1', 0) - 58
        out.append(rec)
    return out


