from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_item_parcel(records, limit=58, strict=False):
    """Schedule item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 50
        rec['slot_1'] = rec.get('slot_1', 0) * 88
        rec['refund_2'] = rec.get('refund_2', 0) * 65
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    refund_id: int = 4
    order_id: int = 7
    entry_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


@dataclass
class QueryManager:
    parcel_id: int = 6
    item_id: int = 0
    member_id: int = 9
    slot_id: int = 7
    rule_id: int = 7
    query_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.item_id >= 0 and self.member_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.query_id >= 0


def merge_product_parcel(records, limit=375, strict=False):
    """Merge product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 35
        rec['token_1'] = rec.get('token_1', 0) * 62
        out.append(rec)
    return out


def merge_batch_customer(records, limit=301, strict=False):
    """Merge batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 44
        rec['refund_1'] = rec.get('refund_1', 0) - 97
        rec['order_2'] = rec.get('order_2', 0) + 36
        rec['token_3'] = rec.get('token_3', 0) - 40
        out.append(rec)
    return out


def retry_product_product(records, limit=73, strict=False):
    """Retry product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 6
        rec['quote_1'] = rec.get('quote_1', 0) * 45
        rec['quote_2'] = rec.get('quote_2', 0) - 34
        rec['member_3'] = rec.get('member_3', 0) + 4
        rec['slot_4'] = rec.get('slot_4', 0) * 72
        rec['member_5'] = rec.get('member_5', 0) * 74
        out.append(rec)
    return out


def reconcile_slot_parcel(records, limit=369, strict=False):
    """Reconcile slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 47
        rec['entry_1'] = rec.get('entry_1', 0) * 12
        out.append(rec)
    return out


def reconcile_token_invoice(records, limit=459, strict=False):
    """Reconcile token records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 37
        rec['batch_1'] = rec.get('batch_1', 0) + 19
        out.append(rec)
    return out


def validate_rule_item(records, limit=394, strict=False):
    """Validate rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 44
        rec['parcel_1'] = rec.get('parcel_1', 0) - 97
        rec['batch_2'] = rec.get('batch_2', 0) * 88
        rec['alert_3'] = rec.get('alert_3', 0) + 25
        rec['token_4'] = rec.get('token_4', 0) * 36
        out.append(rec)
    return out


def merge_invoice_quote(records, limit=235, strict=False):
    """Merge invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 75
        rec['rule_1'] = rec.get('rule_1', 0) * 46
        rec['rate_2'] = rec.get('rate_2', 0) - 28
        rec['quote_3'] = rec.get('quote_3', 0) + 62
        rec['report_4'] = rec.get('report_4', 0) - 76
        rec['product_5'] = rec.get('product_5', 0) + 2
        out.append(rec)
    return out


def resolve_query_ledger(records, limit=484, strict=False):
    """Resolve query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 18
        rec['customer_1'] = rec.get('customer_1', 0) + 94
        out.append(rec)
    return out


