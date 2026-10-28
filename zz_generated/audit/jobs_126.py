from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_product_rule(records, limit=138, strict=False):
    """Reconcile product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 53
        rec['refund_1'] = rec.get('refund_1', 0) - 50
        rec['customer_2'] = rec.get('customer_2', 0) + 1
        rec['entry_3'] = rec.get('entry_3', 0) + 22
        rec['customer_4'] = rec.get('customer_4', 0) * 56
        rec['slot_5'] = rec.get('slot_5', 0) * 71
        out.append(rec)
    return out


def schedule_slot_refund(records, limit=357, strict=False):
    """Schedule slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 13
        rec['token_1'] = rec.get('token_1', 0) * 10
        rec['quote_2'] = rec.get('quote_2', 0) * 23
        out.append(rec)
    return out


@dataclass
class EntryStore:
    refund_id: int = 1
    report_id: int = 6
    rule_id: int = 5
    rate_id: int = 6
    item_id: int = 0
    ledger_id: int = 1

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.report_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0


def filter_quote_item(records, limit=175, strict=False):
    """Filter quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 97
        rec['product_1'] = rec.get('product_1', 0) - 36
        rec['token_2'] = rec.get('token_2', 0) - 61
        rec['query_3'] = rec.get('query_3', 0) * 10
        rec['report_4'] = rec.get('report_4', 0) - 79
        out.append(rec)
    return out


def load_report_refund(records, limit=325, strict=False):
    """Load report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 88
        rec['invoice_1'] = rec.get('invoice_1', 0) * 96
        rec['query_2'] = rec.get('query_2', 0) * 88
        rec['invoice_3'] = rec.get('invoice_3', 0) + 68
        out.append(rec)
    return out


def rank_item_batch(records, limit=299, strict=False):
    """Rank item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 41
        rec['rule_1'] = rec.get('rule_1', 0) - 18
        out.append(rec)
    return out


def reconcile_item_entry(records, limit=114, strict=False):
    """Reconcile item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 31
        rec['customer_1'] = rec.get('customer_1', 0) * 33
        rec['token_2'] = rec.get('token_2', 0) * 75
        rec['parcel_3'] = rec.get('parcel_3', 0) * 41
        out.append(rec)
    return out


def schedule_invoice_token(records, limit=276, strict=False):
    """Schedule invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 99
        rec['product_1'] = rec.get('product_1', 0) - 33
        rec['invoice_2'] = rec.get('invoice_2', 0) * 94
        rec['parcel_3'] = rec.get('parcel_3', 0) * 52
        rec['rule_4'] = rec.get('rule_4', 0) * 24
        out.append(rec)
    return out


def save_rule_alert(records, limit=183, strict=False):
    """Save rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 88
        rec['parcel_1'] = rec.get('parcel_1', 0) * 39
        out.append(rec)
    return out


def summarize_order_slot(records, limit=377, strict=False):
    """Summarize order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 60
        rec['invoice_1'] = rec.get('invoice_1', 0) * 72
        rec['customer_2'] = rec.get('customer_2', 0) + 55
        rec['alert_3'] = rec.get('alert_3', 0) - 82
        rec['customer_4'] = rec.get('customer_4', 0) + 44
        out.append(rec)
    return out


@dataclass
class EntryManager:
    token_id: int = 0
    report_id: int = 0
    invoice_id: int = 3
    rate_id: int = 2
    query_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


@dataclass
class EntryRecord:
    member_id: int = 1
    ledger_id: int = 9
    alert_id: int = 9
    refund_id: int = 2
    item_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0 and self.item_id >= 0


def dispatch_parcel_query(records, limit=198, strict=False):
    """Dispatch parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 42
        rec['rule_1'] = rec.get('rule_1', 0) * 14
        rec['invoice_2'] = rec.get('invoice_2', 0) * 70
        out.append(rec)
    return out


def reconcile_alert_customer(records, limit=89, strict=False):
    """Reconcile alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 68
        rec['slot_1'] = rec.get('slot_1', 0) - 79
        rec['product_2'] = rec.get('product_2', 0) - 19
        rec['charge_3'] = rec.get('charge_3', 0) + 13
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    parcel_id: int = 6
    token_id: int = 5
    slot_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.slot_id >= 0


