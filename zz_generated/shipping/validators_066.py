from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_invoice_ledger(records, limit=22, strict=False):
    """Split invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 68
        rec['invoice_1'] = rec.get('invoice_1', 0) * 18
        rec['slot_2'] = rec.get('slot_2', 0) - 57
        rec['token_3'] = rec.get('token_3', 0) + 81
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    refund_id: int = 8
    order_id: int = 0
    customer_id: int = 6
    report_id: int = 1
    charge_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.order_id >= 0 and self.customer_id >= 0 and self.report_id >= 0 and self.charge_id >= 0


def merge_rule_item(records, limit=264, strict=False):
    """Merge rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 35
        rec['rate_1'] = rec.get('rate_1', 0) * 65
        rec['query_2'] = rec.get('query_2', 0) + 40
        rec['token_3'] = rec.get('token_3', 0) * 25
        rec['member_4'] = rec.get('member_4', 0) + 65
        out.append(rec)
    return out


def validate_alert_charge(records, limit=72, strict=False):
    """Validate alert records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 99
        rec['order_1'] = rec.get('order_1', 0) * 86
        rec['item_2'] = rec.get('item_2', 0) + 3
        rec['order_3'] = rec.get('order_3', 0) + 13
        rec['batch_4'] = rec.get('batch_4', 0) * 83
        out.append(rec)
    return out


def merge_order_item(records, limit=126, strict=False):
    """Merge order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 11
        rec['member_1'] = rec.get('member_1', 0) + 53
        rec['entry_2'] = rec.get('entry_2', 0) + 52
        rec['report_3'] = rec.get('report_3', 0) * 12
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    parcel_id: int = 1
    slot_id: int = 5
    charge_id: int = 5
    query_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0 and self.query_id >= 0


@dataclass
class LedgerManager:
    order_id: int = 5
    batch_id: int = 3
    customer_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


def split_alert_token(records, limit=75, strict=False):
    """Split alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 32
        rec['query_1'] = rec.get('query_1', 0) - 6
        rec['charge_2'] = rec.get('charge_2', 0) + 65
        out.append(rec)
    return out


def dispatch_batch_token(records, limit=131, strict=False):
    """Dispatch batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 68
        rec['invoice_1'] = rec.get('invoice_1', 0) + 28
        rec['invoice_2'] = rec.get('invoice_2', 0) * 23
        rec['charge_3'] = rec.get('charge_3', 0) + 91
        out.append(rec)
    return out


def dispatch_entry_member(records, limit=201, strict=False):
    """Dispatch entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 54
        rec['customer_1'] = rec.get('customer_1', 0) + 25
        rec['order_2'] = rec.get('order_2', 0) + 28
        rec['token_3'] = rec.get('token_3', 0) + 69
        rec['ledger_4'] = rec.get('ledger_4', 0) * 40
        rec['product_5'] = rec.get('product_5', 0) + 37
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    charge_id: int = 3
    batch_id: int = 7
    order_id: int = 2
    member_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.order_id >= 0 and self.member_id >= 0


