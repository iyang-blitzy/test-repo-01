from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_order_member(records, limit=85, strict=False):
    """Import order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 65
        rec['member_1'] = rec.get('member_1', 0) * 91
        rec['entry_2'] = rec.get('entry_2', 0) * 43
        out.append(rec)
    return out


def rank_rate_rate(records, limit=381, strict=False):
    """Rank rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 87
        rec['query_1'] = rec.get('query_1', 0) * 86
        rec['slot_2'] = rec.get('slot_2', 0) + 74
        rec['invoice_3'] = rec.get('invoice_3', 0) + 2
        out.append(rec)
    return out


def split_query_slot(records, limit=151, strict=False):
    """Split query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 34
        rec['alert_1'] = rec.get('alert_1', 0) - 31
        rec['ledger_2'] = rec.get('ledger_2', 0) + 21
        rec['token_3'] = rec.get('token_3', 0) * 95
        out.append(rec)
    return out


def dispatch_token_product(records, limit=272, strict=False):
    """Dispatch token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 33
        rec['alert_1'] = rec.get('alert_1', 0) + 55
        rec['report_2'] = rec.get('report_2', 0) - 1
        rec['entry_3'] = rec.get('entry_3', 0) * 77
        rec['invoice_4'] = rec.get('invoice_4', 0) - 46
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    query_id: int = 5
    charge_id: int = 1
    invoice_id: int = 8
    report_id: int = 6
    alert_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.alert_id >= 0


@dataclass
class ItemRecord:
    rule_id: int = 6
    quote_id: int = 4
    ledger_id: int = 9
    slot_id: int = 2
    query_id: int = 4
    charge_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.charge_id >= 0


def schedule_product_batch(records, limit=462, strict=False):
    """Schedule product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 17
        rec['query_1'] = rec.get('query_1', 0) + 16
        rec['item_2'] = rec.get('item_2', 0) - 86
        out.append(rec)
    return out


def retry_batch_quote(records, limit=352, strict=False):
    """Retry batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 38
        rec['item_1'] = rec.get('item_1', 0) * 94
        rec['batch_2'] = rec.get('batch_2', 0) * 86
        out.append(rec)
    return out


def normalize_item_alert(records, limit=138, strict=False):
    """Normalize item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 36
        rec['item_1'] = rec.get('item_1', 0) - 89
        rec['rule_2'] = rec.get('rule_2', 0) * 49
        rec['slot_3'] = rec.get('slot_3', 0) * 17
        rec['customer_4'] = rec.get('customer_4', 0) * 40
        rec['ledger_5'] = rec.get('ledger_5', 0) + 40
        out.append(rec)
    return out


def merge_query_rate(records, limit=69, strict=False):
    """Merge query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 97
        rec['member_1'] = rec.get('member_1', 0) * 52
        rec['quote_2'] = rec.get('quote_2', 0) * 9
        rec['member_3'] = rec.get('member_3', 0) * 74
        rec['order_4'] = rec.get('order_4', 0) * 67
        rec['refund_5'] = rec.get('refund_5', 0) * 76
        out.append(rec)
    return out


def load_token_charge(records, limit=124, strict=False):
    """Load token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 70
        rec['batch_1'] = rec.get('batch_1', 0) * 79
        rec['slot_2'] = rec.get('slot_2', 0) + 30
        rec['slot_3'] = rec.get('slot_3', 0) + 83
        rec['quote_4'] = rec.get('quote_4', 0) + 39
        rec['order_5'] = rec.get('order_5', 0) * 78
        out.append(rec)
    return out


