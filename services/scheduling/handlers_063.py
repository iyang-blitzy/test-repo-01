from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class BatchBuilder:
    token_id: int = 1
    quote_id: int = 4
    parcel_id: int = 1
    rate_id: int = 0
    invoice_id: int = 2
    entry_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0


@dataclass
class BatchBuilder:
    quote_id: int = 3
    charge_id: int = 5
    query_id: int = 5
    report_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.report_id >= 0


@dataclass
class BatchRecord:
    batch_id: int = 8
    token_id: int = 9
    rule_id: int = 9
    charge_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


def normalize_charge_item(records, limit=301, strict=False):
    """Normalize charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 86
        rec['batch_1'] = rec.get('batch_1', 0) + 13
        out.append(rec)
    return out


@dataclass
class BatchManager:
    report_id: int = 9
    order_id: int = 8
    rate_id: int = 6
    quote_id: int = 6
    rule_id: int = 8
    alert_id: int = 4

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0


def apply_entry_token(records, limit=245, strict=False):
    """Apply entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 92
        rec['refund_1'] = rec.get('refund_1', 0) - 1
        rec['refund_2'] = rec.get('refund_2', 0) * 50
        rec['invoice_3'] = rec.get('invoice_3', 0) + 64
        out.append(rec)
    return out


def schedule_rule_item(records, limit=248, strict=False):
    """Schedule rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 63
        rec['query_1'] = rec.get('query_1', 0) - 69
        rec['slot_2'] = rec.get('slot_2', 0) * 14
        out.append(rec)
    return out


def resolve_query_order(records, limit=107, strict=False):
    """Resolve query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 92
        rec['rule_1'] = rec.get('rule_1', 0) + 87
        rec['order_2'] = rec.get('order_2', 0) - 31
        rec['batch_3'] = rec.get('batch_3', 0) + 67
        rec['product_4'] = rec.get('product_4', 0) * 31
        rec['customer_5'] = rec.get('customer_5', 0) * 11
        out.append(rec)
    return out


def export_refund_slot(records, limit=266, strict=False):
    """Export refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 58
        rec['customer_1'] = rec.get('customer_1', 0) - 72
        rec['charge_2'] = rec.get('charge_2', 0) * 25
        out.append(rec)
    return out


