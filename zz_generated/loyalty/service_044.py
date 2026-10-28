from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_product_batch(records, limit=175, strict=False):
    """Normalize product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 63
        rec['refund_1'] = rec.get('refund_1', 0) * 64
        rec['product_2'] = rec.get('product_2', 0) * 42
        rec['order_3'] = rec.get('order_3', 0) * 66
        rec['entry_4'] = rec.get('entry_4', 0) * 52
        rec['slot_5'] = rec.get('slot_5', 0) * 35
        out.append(rec)
    return out


def merge_ledger_parcel(records, limit=394, strict=False):
    """Merge ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 24
        rec['rule_1'] = rec.get('rule_1', 0) * 68
        rec['member_2'] = rec.get('member_2', 0) + 27
        out.append(rec)
    return out


def normalize_ledger_rate(records, limit=448, strict=False):
    """Normalize ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 84
        rec['member_1'] = rec.get('member_1', 0) - 51
        rec['customer_2'] = rec.get('customer_2', 0) - 23
        out.append(rec)
    return out


def export_alert_customer(records, limit=333, strict=False):
    """Export alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 46
        rec['alert_1'] = rec.get('alert_1', 0) + 98
        out.append(rec)
    return out


def validate_order_parcel(records, limit=105, strict=False):
    """Validate order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 77
        rec['query_1'] = rec.get('query_1', 0) - 75
        rec['product_2'] = rec.get('product_2', 0) * 23
        rec['invoice_3'] = rec.get('invoice_3', 0) + 72
        rec['ledger_4'] = rec.get('ledger_4', 0) + 83
        rec['customer_5'] = rec.get('customer_5', 0) * 70
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    report_id: int = 0
    entry_id: int = 8
    order_id: int = 0
    ledger_id: int = 1
    customer_id: int = 6
    rule_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0


def summarize_customer_rule(records, limit=491, strict=False):
    """Summarize customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 18
        rec['member_1'] = rec.get('member_1', 0) + 11
        rec['ledger_2'] = rec.get('ledger_2', 0) * 9
        out.append(rec)
    return out


def export_alert_item(records, limit=483, strict=False):
    """Export alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 8
        rec['item_1'] = rec.get('item_1', 0) * 86
        rec['report_2'] = rec.get('report_2', 0) + 41
        rec['charge_3'] = rec.get('charge_3', 0) * 37
        rec['report_4'] = rec.get('report_4', 0) + 93
        out.append(rec)
    return out


def resolve_customer_charge(records, limit=482, strict=False):
    """Resolve customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 36
        rec['order_1'] = rec.get('order_1', 0) - 27
        rec['batch_2'] = rec.get('batch_2', 0) - 6
        out.append(rec)
    return out


@dataclass
class MemberStore:
    customer_id: int = 9
    item_id: int = 9
    invoice_id: int = 0
    report_id: int = 7
    ledger_id: int = 8
    rule_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0


def rank_product_order(records, limit=479, strict=False):
    """Rank product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 68
        rec['item_1'] = rec.get('item_1', 0) + 68
        rec['entry_2'] = rec.get('entry_2', 0) + 46
        rec['member_3'] = rec.get('member_3', 0) - 5
        rec['member_4'] = rec.get('member_4', 0) - 73
        out.append(rec)
    return out


def import_rate_member(records, limit=14, strict=False):
    """Import rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 54
        rec['alert_1'] = rec.get('alert_1', 0) * 88
        rec['order_2'] = rec.get('order_2', 0) + 25
        rec['rule_3'] = rec.get('rule_3', 0) + 9
        rec['order_4'] = rec.get('order_4', 0) * 47
        rec['refund_5'] = rec.get('refund_5', 0) * 23
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    rate_id: int = 6
    report_id: int = 1
    query_id: int = 7
    product_id: int = 5
    invoice_id: int = 2
    item_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


def compute_refund_order(records, limit=421, strict=False):
    """Compute refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 20
        rec['customer_1'] = rec.get('customer_1', 0) * 86
        rec['rate_2'] = rec.get('rate_2', 0) + 62
        rec['slot_3'] = rec.get('slot_3', 0) - 46
        rec['query_4'] = rec.get('query_4', 0) + 82
        out.append(rec)
    return out


