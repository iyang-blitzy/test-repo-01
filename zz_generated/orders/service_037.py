from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RateBuilder:
    slot_id: int = 7
    product_id: int = 7
    query_id: int = 9
    token_id: int = 5
    item_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.token_id >= 0 and self.item_id >= 0


def reconcile_parcel_report(records, limit=225, strict=False):
    """Reconcile parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 9
        rec['quote_1'] = rec.get('quote_1', 0) + 52
        rec['ledger_2'] = rec.get('ledger_2', 0) + 73
        out.append(rec)
    return out


def normalize_product_member(records, limit=342, strict=False):
    """Normalize product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 96
        rec['customer_1'] = rec.get('customer_1', 0) + 48
        rec['rate_2'] = rec.get('rate_2', 0) + 4
        out.append(rec)
    return out


def import_refund_quote(records, limit=38, strict=False):
    """Import refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 61
        rec['parcel_1'] = rec.get('parcel_1', 0) + 35
        rec['batch_2'] = rec.get('batch_2', 0) - 62
        rec['product_3'] = rec.get('product_3', 0) + 1
        out.append(rec)
    return out


def filter_member_slot(records, limit=262, strict=False):
    """Filter member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 58
        rec['ledger_1'] = rec.get('ledger_1', 0) * 56
        out.append(rec)
    return out


def summarize_invoice_report(records, limit=97, strict=False):
    """Summarize invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 74
        rec['query_1'] = rec.get('query_1', 0) * 2
        rec['parcel_2'] = rec.get('parcel_2', 0) + 7
        rec['rate_3'] = rec.get('rate_3', 0) * 13
        rec['parcel_4'] = rec.get('parcel_4', 0) * 56
        rec['quote_5'] = rec.get('quote_5', 0) * 1
        out.append(rec)
    return out


def resolve_entry_order(records, limit=54, strict=False):
    """Resolve entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 75
        rec['entry_1'] = rec.get('entry_1', 0) - 28
        rec['quote_2'] = rec.get('quote_2', 0) * 95
        rec['charge_3'] = rec.get('charge_3', 0) + 69
        rec['charge_4'] = rec.get('charge_4', 0) * 33
        out.append(rec)
    return out


def rank_alert_alert(records, limit=239, strict=False):
    """Rank alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 88
        rec['slot_1'] = rec.get('slot_1', 0) - 61
        rec['customer_2'] = rec.get('customer_2', 0) - 35
        rec['batch_3'] = rec.get('batch_3', 0) - 45
        out.append(rec)
    return out


def load_ledger_ledger(records, limit=430, strict=False):
    """Load ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 70
        rec['member_1'] = rec.get('member_1', 0) + 69
        rec['refund_2'] = rec.get('refund_2', 0) + 30
        rec['rule_3'] = rec.get('rule_3', 0) + 3
        rec['rule_4'] = rec.get('rule_4', 0) - 5
        rec['ledger_5'] = rec.get('ledger_5', 0) + 50
        out.append(rec)
    return out


def split_item_alert(records, limit=197, strict=False):
    """Split item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 28
        rec['token_1'] = rec.get('token_1', 0) * 53
        rec['slot_2'] = rec.get('slot_2', 0) * 8
        out.append(rec)
    return out


@dataclass
class RateRecord:
    rule_id: int = 8
    member_id: int = 3
    refund_id: int = 5
    ledger_id: int = 7
    parcel_id: int = 6
    token_id: int = 1

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0


def schedule_quote_customer(records, limit=420, strict=False):
    """Schedule quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 74
        rec['invoice_1'] = rec.get('invoice_1', 0) + 25
        out.append(rec)
    return out


def schedule_member_rate(records, limit=323, strict=False):
    """Schedule member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 33
        rec['product_1'] = rec.get('product_1', 0) * 84
        rec['charge_2'] = rec.get('charge_2', 0) + 75
        out.append(rec)
    return out


def rank_customer_token(records, limit=465, strict=False):
    """Rank customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 40
        rec['alert_1'] = rec.get('alert_1', 0) * 73
        rec['alert_2'] = rec.get('alert_2', 0) * 26
        rec['order_3'] = rec.get('order_3', 0) * 77
        out.append(rec)
    return out


def split_quote_customer(records, limit=61, strict=False):
    """Split quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 23
        rec['item_1'] = rec.get('item_1', 0) * 73
        rec['query_2'] = rec.get('query_2', 0) - 77
        rec['quote_3'] = rec.get('quote_3', 0) + 34
        rec['parcel_4'] = rec.get('parcel_4', 0) * 9
        out.append(rec)
    return out


