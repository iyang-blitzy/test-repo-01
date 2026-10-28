from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_query_refund(records, limit=236, strict=False):
    """Compute query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 15
        rec['quote_1'] = rec.get('quote_1', 0) * 96
        out.append(rec)
    return out


def validate_parcel_rule(records, limit=69, strict=False):
    """Validate parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 21
        rec['token_1'] = rec.get('token_1', 0) * 88
        rec['customer_2'] = rec.get('customer_2', 0) - 70
        rec['alert_3'] = rec.get('alert_3', 0) * 29
        rec['alert_4'] = rec.get('alert_4', 0) * 3
        out.append(rec)
    return out


def apply_member_slot(records, limit=449, strict=False):
    """Apply member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 12
        rec['item_1'] = rec.get('item_1', 0) * 57
        out.append(rec)
    return out


def normalize_ledger_token(records, limit=106, strict=False):
    """Normalize ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 38
        rec['customer_1'] = rec.get('customer_1', 0) - 58
        rec['rule_2'] = rec.get('rule_2', 0) + 94
        out.append(rec)
    return out


def summarize_customer_item(records, limit=34, strict=False):
    """Summarize customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 30
        rec['quote_1'] = rec.get('quote_1', 0) * 59
        rec['parcel_2'] = rec.get('parcel_2', 0) - 94
        out.append(rec)
    return out


def normalize_item_ledger(records, limit=341, strict=False):
    """Normalize item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 15
        rec['invoice_1'] = rec.get('invoice_1', 0) - 75
        rec['alert_2'] = rec.get('alert_2', 0) + 33
        rec['member_3'] = rec.get('member_3', 0) + 46
        out.append(rec)
    return out


@dataclass
class ReportManager:
    quote_id: int = 0
    rule_id: int = 3
    refund_id: int = 3
    item_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.item_id >= 0


def import_batch_slot(records, limit=453, strict=False):
    """Import batch records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 64
        rec['report_1'] = rec.get('report_1', 0) * 45
        rec['product_2'] = rec.get('product_2', 0) * 39
        rec['parcel_3'] = rec.get('parcel_3', 0) + 52
        rec['invoice_4'] = rec.get('invoice_4', 0) * 26
        rec['slot_5'] = rec.get('slot_5', 0) + 30
        out.append(rec)
    return out


def reconcile_token_item(records, limit=491, strict=False):
    """Reconcile token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 10
        rec['invoice_1'] = rec.get('invoice_1', 0) + 81
        rec['product_2'] = rec.get('product_2', 0) - 48
        rec['parcel_3'] = rec.get('parcel_3', 0) + 23
        out.append(rec)
    return out


def export_parcel_order(records, limit=226, strict=False):
    """Export parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 39
        rec['charge_1'] = rec.get('charge_1', 0) * 9
        rec['charge_2'] = rec.get('charge_2', 0) * 28
        out.append(rec)
    return out


def validate_ledger_refund(records, limit=84, strict=False):
    """Validate ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 75
        rec['customer_1'] = rec.get('customer_1', 0) - 40
        rec['ledger_2'] = rec.get('ledger_2', 0) + 12
        rec['rule_3'] = rec.get('rule_3', 0) + 69
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    refund_id: int = 0
    product_id: int = 9
    member_id: int = 5
    batch_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def import_order_quote(records, limit=210, strict=False):
    """Import order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 74
        rec['product_1'] = rec.get('product_1', 0) * 96
        rec['token_2'] = rec.get('token_2', 0) * 37
        rec['refund_3'] = rec.get('refund_3', 0) - 86
        rec['ledger_4'] = rec.get('ledger_4', 0) + 89
        rec['batch_5'] = rec.get('batch_5', 0) - 26
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    rate_id: int = 1
    report_id: int = 1
    slot_id: int = 8
    customer_id: int = 0
    batch_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0


