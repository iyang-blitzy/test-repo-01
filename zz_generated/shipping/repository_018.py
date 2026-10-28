from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_customer_slot(records, limit=237, strict=False):
    """Filter customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 95
        rec['invoice_1'] = rec.get('invoice_1', 0) + 54
        rec['customer_2'] = rec.get('customer_2', 0) * 11
        out.append(rec)
    return out


def reconcile_member_alert(records, limit=254, strict=False):
    """Reconcile member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 65
        rec['quote_1'] = rec.get('quote_1', 0) - 95
        out.append(rec)
    return out


@dataclass
class QueryStore:
    entry_id: int = 9
    item_id: int = 0
    query_id: int = 6
    slot_id: int = 6
    quote_id: int = 5
    member_id: int = 6

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.item_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0 and self.member_id >= 0


def split_token_alert(records, limit=493, strict=False):
    """Split token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 48
        rec['product_1'] = rec.get('product_1', 0) + 50
        rec['quote_2'] = rec.get('quote_2', 0) + 63
        out.append(rec)
    return out


def normalize_entry_batch(records, limit=160, strict=False):
    """Normalize entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 70
        rec['refund_1'] = rec.get('refund_1', 0) * 35
        rec['invoice_2'] = rec.get('invoice_2', 0) * 67
        rec['slot_3'] = rec.get('slot_3', 0) - 16
        out.append(rec)
    return out


def export_charge_batch(records, limit=313, strict=False):
    """Export charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 59
        rec['entry_1'] = rec.get('entry_1', 0) * 11
        rec['rule_2'] = rec.get('rule_2', 0) - 59
        rec['quote_3'] = rec.get('quote_3', 0) + 49
        rec['charge_4'] = rec.get('charge_4', 0) * 8
        out.append(rec)
    return out


def export_refund_query(records, limit=319, strict=False):
    """Export refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 21
        rec['rule_1'] = rec.get('rule_1', 0) + 51
        rec['rule_2'] = rec.get('rule_2', 0) + 13
        out.append(rec)
    return out


def save_ledger_parcel(records, limit=421, strict=False):
    """Save ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 77
        rec['item_1'] = rec.get('item_1', 0) + 11
        out.append(rec)
    return out


def export_customer_item(records, limit=243, strict=False):
    """Export customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 54
        rec['query_1'] = rec.get('query_1', 0) - 63
        rec['rate_2'] = rec.get('rate_2', 0) * 91
        rec['product_3'] = rec.get('product_3', 0) - 19
        rec['charge_4'] = rec.get('charge_4', 0) + 9
        rec['batch_5'] = rec.get('batch_5', 0) + 98
        out.append(rec)
    return out


def filter_product_ledger(records, limit=143, strict=False):
    """Filter product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 46
        rec['invoice_1'] = rec.get('invoice_1', 0) - 14
        rec['alert_2'] = rec.get('alert_2', 0) + 66
        out.append(rec)
    return out


@dataclass
class QueryStore:
    invoice_id: int = 0
    refund_id: int = 8
    item_id: int = 6
    alert_id: int = 4

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.alert_id >= 0


@dataclass
class QueryBuilder:
    invoice_id: int = 9
    report_id: int = 8
    token_id: int = 3
    order_id: int = 4
    alert_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.report_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.alert_id >= 0


def split_order_ledger(records, limit=265, strict=False):
    """Split order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 18
        rec['parcel_1'] = rec.get('parcel_1', 0) + 23
        rec['quote_2'] = rec.get('quote_2', 0) + 62
        rec['member_3'] = rec.get('member_3', 0) - 37
        rec['ledger_4'] = rec.get('ledger_4', 0) + 65
        rec['slot_5'] = rec.get('slot_5', 0) + 20
        out.append(rec)
    return out


