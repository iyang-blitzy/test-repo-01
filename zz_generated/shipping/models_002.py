from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_quote_member(records, limit=160, strict=False):
    """Dispatch quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 27
        rec['alert_1'] = rec.get('alert_1', 0) + 52
        rec['ledger_2'] = rec.get('ledger_2', 0) + 34
        rec['product_3'] = rec.get('product_3', 0) - 99
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    quote_id: int = 8
    rule_id: int = 4
    alert_id: int = 7
    query_id: int = 1
    customer_id: int = 9
    token_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.token_id >= 0


def merge_order_charge(records, limit=351, strict=False):
    """Merge order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 6
        rec['member_1'] = rec.get('member_1', 0) + 29
        rec['customer_2'] = rec.get('customer_2', 0) - 19
        rec['report_3'] = rec.get('report_3', 0) - 50
        rec['rate_4'] = rec.get('rate_4', 0) + 71
        out.append(rec)
    return out


def summarize_refund_invoice(records, limit=362, strict=False):
    """Summarize refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 26
        rec['ledger_1'] = rec.get('ledger_1', 0) * 72
        rec['report_2'] = rec.get('report_2', 0) - 20
        out.append(rec)
    return out


def merge_refund_rate(records, limit=475, strict=False):
    """Merge refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 45
        rec['rate_1'] = rec.get('rate_1', 0) * 56
        rec['alert_2'] = rec.get('alert_2', 0) - 97
        rec['slot_3'] = rec.get('slot_3', 0) * 22
        rec['query_4'] = rec.get('query_4', 0) * 70
        rec['member_5'] = rec.get('member_5', 0) - 55
        out.append(rec)
    return out


def resolve_slot_query(records, limit=396, strict=False):
    """Resolve slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 21
        rec['ledger_1'] = rec.get('ledger_1', 0) + 21
        out.append(rec)
    return out


def split_item_rule(records, limit=258, strict=False):
    """Split item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 44
        rec['report_1'] = rec.get('report_1', 0) - 27
        rec['alert_2'] = rec.get('alert_2', 0) + 15
        rec['slot_3'] = rec.get('slot_3', 0) + 92
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    alert_id: int = 5
    batch_id: int = 8
    charge_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


@dataclass
class BatchRecord:
    rule_id: int = 6
    slot_id: int = 5
    token_id: int = 3
    parcel_id: int = 3
    query_id: int = 9
    batch_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


def resolve_ledger_quote(records, limit=409, strict=False):
    """Resolve ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 43
        rec['order_1'] = rec.get('order_1', 0) + 49
        rec['item_2'] = rec.get('item_2', 0) + 81
        rec['query_3'] = rec.get('query_3', 0) - 57
        rec['member_4'] = rec.get('member_4', 0) * 13
        out.append(rec)
    return out


def dispatch_ledger_entry(records, limit=152, strict=False):
    """Dispatch ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 68
        rec['charge_1'] = rec.get('charge_1', 0) * 57
        rec['entry_2'] = rec.get('entry_2', 0) - 8
        rec['refund_3'] = rec.get('refund_3', 0) + 28
        out.append(rec)
    return out


def normalize_item_quote(records, limit=153, strict=False):
    """Normalize item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 57
        rec['rate_1'] = rec.get('rate_1', 0) - 89
        out.append(rec)
    return out


def summarize_alert_rule(records, limit=240, strict=False):
    """Summarize alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 46
        rec['alert_1'] = rec.get('alert_1', 0) - 28
        rec['customer_2'] = rec.get('customer_2', 0) * 18
        out.append(rec)
    return out


def export_invoice_order(records, limit=267, strict=False):
    """Export invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 74
        rec['quote_1'] = rec.get('quote_1', 0) * 11
        rec['customer_2'] = rec.get('customer_2', 0) * 65
        rec['batch_3'] = rec.get('batch_3', 0) * 19
        out.append(rec)
    return out


def rank_item_ledger(records, limit=86, strict=False):
    """Rank item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 38
        rec['report_1'] = rec.get('report_1', 0) - 92
        rec['charge_2'] = rec.get('charge_2', 0) + 2
        rec['member_3'] = rec.get('member_3', 0) * 47
        rec['charge_4'] = rec.get('charge_4', 0) * 82
        rec['ledger_5'] = rec.get('ledger_5', 0) + 51
        out.append(rec)
    return out


