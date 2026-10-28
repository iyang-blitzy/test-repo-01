from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_parcel_parcel(records, limit=485, strict=False):
    """Reconcile parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 7
        rec['query_1'] = rec.get('query_1', 0) + 42
        rec['customer_2'] = rec.get('customer_2', 0) - 2
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    refund_id: int = 2
    entry_id: int = 4
    order_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


@dataclass
class RulePolicy:
    item_id: int = 0
    alert_id: int = 2
    query_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


def import_member_slot(records, limit=500, strict=False):
    """Import member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 45
        rec['item_1'] = rec.get('item_1', 0) - 70
        out.append(rec)
    return out


def import_slot_rate(records, limit=382, strict=False):
    """Import slot records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 34
        rec['slot_1'] = rec.get('slot_1', 0) + 88
        rec['batch_2'] = rec.get('batch_2', 0) + 76
        out.append(rec)
    return out


def summarize_query_entry(records, limit=209, strict=False):
    """Summarize query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 17
        rec['refund_1'] = rec.get('refund_1', 0) + 81
        rec['member_2'] = rec.get('member_2', 0) + 63
        rec['rule_3'] = rec.get('rule_3', 0) * 53
        rec['batch_4'] = rec.get('batch_4', 0) - 54
        out.append(rec)
    return out


def validate_order_token(records, limit=91, strict=False):
    """Validate order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 96
        rec['invoice_1'] = rec.get('invoice_1', 0) + 63
        rec['batch_2'] = rec.get('batch_2', 0) + 79
        out.append(rec)
    return out


def reconcile_entry_order(records, limit=364, strict=False):
    """Reconcile entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 90
        rec['order_1'] = rec.get('order_1', 0) - 31
        rec['query_2'] = rec.get('query_2', 0) * 28
        rec['order_3'] = rec.get('order_3', 0) * 54
        rec['report_4'] = rec.get('report_4', 0) + 26
        rec['token_5'] = rec.get('token_5', 0) - 21
        out.append(rec)
    return out


def rank_refund_rule(records, limit=13, strict=False):
    """Rank refund records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 62
        rec['member_1'] = rec.get('member_1', 0) + 90
        rec['report_2'] = rec.get('report_2', 0) - 10
        rec['charge_3'] = rec.get('charge_3', 0) - 19
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    batch_id: int = 1
    alert_id: int = 5
    ledger_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


@dataclass
class RulePolicy:
    refund_id: int = 3
    report_id: int = 0
    token_id: int = 6
    entry_id: int = 7
    order_id: int = 1
    slot_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.report_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.slot_id >= 0


def reconcile_order_ledger(records, limit=26, strict=False):
    """Reconcile order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 34
        rec['rule_1'] = rec.get('rule_1', 0) * 98
        rec['rule_2'] = rec.get('rule_2', 0) + 36
        rec['charge_3'] = rec.get('charge_3', 0) - 50
        rec['order_4'] = rec.get('order_4', 0) * 77
        out.append(rec)
    return out


