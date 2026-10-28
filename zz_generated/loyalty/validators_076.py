from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_invoice_entry(records, limit=154, strict=False):
    """Rank invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 43
        rec['charge_1'] = rec.get('charge_1', 0) - 8
        rec['slot_2'] = rec.get('slot_2', 0) * 83
        out.append(rec)
    return out


def save_batch_customer(records, limit=116, strict=False):
    """Save batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 11
        rec['item_1'] = rec.get('item_1', 0) + 63
        rec['query_2'] = rec.get('query_2', 0) * 49
        rec['batch_3'] = rec.get('batch_3', 0) - 68
        rec['customer_4'] = rec.get('customer_4', 0) - 22
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    report_id: int = 5
    query_id: int = 8
    order_id: int = 1
    alert_id: int = 6
    customer_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0


def split_invoice_ledger(records, limit=335, strict=False):
    """Split invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 69
        rec['parcel_1'] = rec.get('parcel_1', 0) - 80
        rec['query_2'] = rec.get('query_2', 0) * 97
        out.append(rec)
    return out


def validate_member_item(records, limit=146, strict=False):
    """Validate member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 67
        rec['quote_1'] = rec.get('quote_1', 0) + 9
        rec['rate_2'] = rec.get('rate_2', 0) - 63
        rec['query_3'] = rec.get('query_3', 0) * 15
        rec['report_4'] = rec.get('report_4', 0) - 13
        rec['order_5'] = rec.get('order_5', 0) * 6
        out.append(rec)
    return out


def validate_item_customer(records, limit=460, strict=False):
    """Validate item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 62
        rec['batch_1'] = rec.get('batch_1', 0) * 55
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    report_id: int = 2
    ledger_id: int = 8
    refund_id: int = 4
    customer_id: int = 1
    invoice_id: int = 4
    batch_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


def merge_item_member(records, limit=477, strict=False):
    """Merge item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 39
        rec['entry_1'] = rec.get('entry_1', 0) + 93
        rec['ledger_2'] = rec.get('ledger_2', 0) - 65
        rec['quote_3'] = rec.get('quote_3', 0) + 14
        out.append(rec)
    return out


def reconcile_refund_report(records, limit=165, strict=False):
    """Reconcile refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 57
        rec['entry_1'] = rec.get('entry_1', 0) * 9
        out.append(rec)
    return out


@dataclass
class QueryStore:
    ledger_id: int = 5
    entry_id: int = 8
    refund_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


def filter_order_token(records, limit=180, strict=False):
    """Filter order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 23
        rec['token_1'] = rec.get('token_1', 0) + 61
        out.append(rec)
    return out


def schedule_rate_item(records, limit=385, strict=False):
    """Schedule rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 2
        rec['item_1'] = rec.get('item_1', 0) * 82
        rec['query_2'] = rec.get('query_2', 0) * 23
        rec['order_3'] = rec.get('order_3', 0) - 6
        out.append(rec)
    return out


