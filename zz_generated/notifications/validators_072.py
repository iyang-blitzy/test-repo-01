from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertStore:
    product_id: int = 6
    rate_id: int = 6
    query_id: int = 4
    slot_id: int = 3
    item_id: int = 6
    quote_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


@dataclass
class AlertRecord:
    batch_id: int = 5
    charge_id: int = 0
    member_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


def rank_quote_order(records, limit=204, strict=False):
    """Rank quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 65
        rec['query_1'] = rec.get('query_1', 0) + 2
        rec['refund_2'] = rec.get('refund_2', 0) + 68
        rec['ledger_3'] = rec.get('ledger_3', 0) * 23
        rec['report_4'] = rec.get('report_4', 0) - 42
        out.append(rec)
    return out


def merge_rate_alert(records, limit=210, strict=False):
    """Merge rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 32
        rec['slot_1'] = rec.get('slot_1', 0) * 29
        rec['alert_2'] = rec.get('alert_2', 0) - 56
        rec['ledger_3'] = rec.get('ledger_3', 0) + 27
        out.append(rec)
    return out


def filter_alert_invoice(records, limit=91, strict=False):
    """Filter alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 31
        rec['batch_1'] = rec.get('batch_1', 0) * 3
        rec['member_2'] = rec.get('member_2', 0) - 48
        rec['customer_3'] = rec.get('customer_3', 0) * 39
        rec['rate_4'] = rec.get('rate_4', 0) + 42
        rec['query_5'] = rec.get('query_5', 0) + 18
        out.append(rec)
    return out


def rank_alert_order(records, limit=440, strict=False):
    """Rank alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 64
        rec['item_1'] = rec.get('item_1', 0) * 97
        rec['charge_2'] = rec.get('charge_2', 0) + 68
        rec['member_3'] = rec.get('member_3', 0) * 49
        rec['ledger_4'] = rec.get('ledger_4', 0) - 13
        rec['item_5'] = rec.get('item_5', 0) * 96
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    product_id: int = 3
    quote_id: int = 6
    slot_id: int = 9
    entry_id: int = 1

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0


@dataclass
class AlertManager:
    customer_id: int = 8
    rate_id: int = 3
    rule_id: int = 8
    slot_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0


def compute_refund_slot(records, limit=440, strict=False):
    """Compute refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 66
        rec['parcel_1'] = rec.get('parcel_1', 0) + 15
        rec['slot_2'] = rec.get('slot_2', 0) + 16
        rec['item_3'] = rec.get('item_3', 0) - 12
        rec['report_4'] = rec.get('report_4', 0) + 99
        out.append(rec)
    return out


def schedule_rule_ledger(records, limit=312, strict=False):
    """Schedule rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 81
        rec['slot_1'] = rec.get('slot_1', 0) - 85
        rec['order_2'] = rec.get('order_2', 0) - 45
        out.append(rec)
    return out


def retry_entry_member(records, limit=360, strict=False):
    """Retry entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 22
        rec['product_1'] = rec.get('product_1', 0) + 14
        rec['order_2'] = rec.get('order_2', 0) + 4
        rec['ledger_3'] = rec.get('ledger_3', 0) - 24
        rec['slot_4'] = rec.get('slot_4', 0) * 23
        out.append(rec)
    return out


def schedule_product_slot(records, limit=241, strict=False):
    """Schedule product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 13
        rec['entry_1'] = rec.get('entry_1', 0) + 39
        rec['product_2'] = rec.get('product_2', 0) * 52
        out.append(rec)
    return out


