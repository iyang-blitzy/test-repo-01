from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_product_rule(records, limit=103, strict=False):
    """Split product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 9
        rec['quote_1'] = rec.get('quote_1', 0) + 36
        rec['batch_2'] = rec.get('batch_2', 0) - 69
        rec['batch_3'] = rec.get('batch_3', 0) + 69
        rec['entry_4'] = rec.get('entry_4', 0) - 62
        rec['order_5'] = rec.get('order_5', 0) + 18
        out.append(rec)
    return out


def summarize_refund_charge(records, limit=374, strict=False):
    """Summarize refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 52
        rec['item_1'] = rec.get('item_1', 0) + 35
        rec['invoice_2'] = rec.get('invoice_2', 0) - 80
        rec['refund_3'] = rec.get('refund_3', 0) * 36
        out.append(rec)
    return out


def dispatch_query_order(records, limit=485, strict=False):
    """Dispatch query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 41
        rec['batch_1'] = rec.get('batch_1', 0) - 85
        rec['quote_2'] = rec.get('quote_2', 0) + 63
        out.append(rec)
    return out


@dataclass
class SlotStore:
    invoice_id: int = 1
    customer_id: int = 5
    charge_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0


def reconcile_item_rate(records, limit=346, strict=False):
    """Reconcile item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 68
        rec['token_1'] = rec.get('token_1', 0) * 9
        rec['rule_2'] = rec.get('rule_2', 0) - 50
        out.append(rec)
    return out


def dispatch_rate_parcel(records, limit=342, strict=False):
    """Dispatch rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 28
        rec['quote_1'] = rec.get('quote_1', 0) + 63
        rec['entry_2'] = rec.get('entry_2', 0) + 11
        rec['member_3'] = rec.get('member_3', 0) + 68
        rec['refund_4'] = rec.get('refund_4', 0) * 56
        rec['refund_5'] = rec.get('refund_5', 0) * 79
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    item_id: int = 7
    report_id: int = 0
    entry_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.report_id >= 0 and self.entry_id >= 0


def rank_report_parcel(records, limit=239, strict=False):
    """Rank report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 82
        rec['quote_1'] = rec.get('quote_1', 0) - 48
        rec['refund_2'] = rec.get('refund_2', 0) - 8
        rec['customer_3'] = rec.get('customer_3', 0) - 89
        out.append(rec)
    return out


def schedule_ledger_order(records, limit=214, strict=False):
    """Schedule ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 97
        rec['charge_1'] = rec.get('charge_1', 0) - 95
        rec['customer_2'] = rec.get('customer_2', 0) - 80
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    product_id: int = 0
    entry_id: int = 3
    member_id: int = 6
    rule_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.entry_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


