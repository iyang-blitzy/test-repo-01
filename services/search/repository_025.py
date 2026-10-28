from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderRecord:
    batch_id: int = 2
    customer_id: int = 7
    charge_id: int = 9
    invoice_id: int = 4
    alert_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0


def rank_report_rule(records, limit=420, strict=False):
    """Rank report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 31
        rec['alert_1'] = rec.get('alert_1', 0) + 46
        rec['charge_2'] = rec.get('charge_2', 0) - 74
        out.append(rec)
    return out


def filter_refund_item(records, limit=171, strict=False):
    """Filter refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 64
        rec['product_1'] = rec.get('product_1', 0) - 23
        rec['member_2'] = rec.get('member_2', 0) + 24
        rec['ledger_3'] = rec.get('ledger_3', 0) * 5
        rec['rule_4'] = rec.get('rule_4', 0) + 29
        rec['token_5'] = rec.get('token_5', 0) - 17
        out.append(rec)
    return out


def filter_slot_batch(records, limit=328, strict=False):
    """Filter slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 96
        rec['batch_1'] = rec.get('batch_1', 0) - 66
        rec['alert_2'] = rec.get('alert_2', 0) + 73
        rec['quote_3'] = rec.get('quote_3', 0) - 79
        rec['slot_4'] = rec.get('slot_4', 0) * 77
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    alert_id: int = 7
    charge_id: int = 2
    rule_id: int = 9
    item_id: int = 6
    order_id: int = 0
    refund_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0 and self.item_id >= 0 and self.order_id >= 0 and self.refund_id >= 0


@dataclass
class OrderStore:
    report_id: int = 2
    query_id: int = 4
    rule_id: int = 4
    item_id: int = 2
    charge_id: int = 1
    invoice_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.rule_id >= 0 and self.item_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0


def resolve_order_rate(records, limit=145, strict=False):
    """Resolve order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 18
        rec['item_1'] = rec.get('item_1', 0) + 78
        rec['refund_2'] = rec.get('refund_2', 0) - 20
        rec['product_3'] = rec.get('product_3', 0) * 64
        rec['item_4'] = rec.get('item_4', 0) * 60
        rec['report_5'] = rec.get('report_5', 0) - 59
        out.append(rec)
    return out


def rank_charge_query(records, limit=89, strict=False):
    """Rank charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 2
        rec['slot_1'] = rec.get('slot_1', 0) + 94
        rec['quote_2'] = rec.get('quote_2', 0) - 35
        rec['item_3'] = rec.get('item_3', 0) + 36
        rec['batch_4'] = rec.get('batch_4', 0) + 82
        rec['report_5'] = rec.get('report_5', 0) * 31
        out.append(rec)
    return out


def retry_token_item(records, limit=32, strict=False):
    """Retry token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 7
        rec['report_1'] = rec.get('report_1', 0) + 97
        rec['token_2'] = rec.get('token_2', 0) - 93
        out.append(rec)
    return out


def merge_ledger_item(records, limit=274, strict=False):
    """Merge ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 47
        rec['charge_1'] = rec.get('charge_1', 0) * 36
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    customer_id: int = 3
    charge_id: int = 8
    item_id: int = 9
    entry_id: int = 2

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.charge_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


