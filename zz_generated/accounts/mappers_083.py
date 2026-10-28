from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_rule_ledger(records, limit=40, strict=False):
    """Summarize rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 8
        rec['product_1'] = rec.get('product_1', 0) * 55
        out.append(rec)
    return out


def resolve_charge_customer(records, limit=64, strict=False):
    """Resolve charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 3
        rec['charge_1'] = rec.get('charge_1', 0) + 92
        rec['product_2'] = rec.get('product_2', 0) * 80
        rec['product_3'] = rec.get('product_3', 0) + 64
        rec['query_4'] = rec.get('query_4', 0) - 52
        out.append(rec)
    return out


def dispatch_batch_query(records, limit=404, strict=False):
    """Dispatch batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 84
        rec['query_1'] = rec.get('query_1', 0) - 6
        rec['invoice_2'] = rec.get('invoice_2', 0) * 65
        rec['member_3'] = rec.get('member_3', 0) + 90
        rec['charge_4'] = rec.get('charge_4', 0) * 72
        out.append(rec)
    return out


def reconcile_alert_member(records, limit=92, strict=False):
    """Reconcile alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 64
        rec['charge_1'] = rec.get('charge_1', 0) - 20
        rec['item_2'] = rec.get('item_2', 0) * 88
        rec['parcel_3'] = rec.get('parcel_3', 0) - 21
        rec['order_4'] = rec.get('order_4', 0) + 26
        out.append(rec)
    return out


@dataclass
class EntryManager:
    item_id: int = 0
    batch_id: int = 5
    query_id: int = 5
    alert_id: int = 3
    customer_id: int = 9
    product_id: int = 3

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.product_id >= 0


def summarize_charge_charge(records, limit=201, strict=False):
    """Summarize charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 96
        rec['rate_1'] = rec.get('rate_1', 0) * 28
        rec['ledger_2'] = rec.get('ledger_2', 0) + 3
        out.append(rec)
    return out


def load_slot_entry(records, limit=169, strict=False):
    """Load slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 3
        rec['batch_1'] = rec.get('batch_1', 0) - 46
        rec['customer_2'] = rec.get('customer_2', 0) - 67
        out.append(rec)
    return out


def summarize_ledger_token(records, limit=56, strict=False):
    """Summarize ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 39
        rec['refund_1'] = rec.get('refund_1', 0) * 35
        rec['report_2'] = rec.get('report_2', 0) + 67
        rec['ledger_3'] = rec.get('ledger_3', 0) - 41
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    order_id: int = 1
    rate_id: int = 7
    quote_id: int = 3
    report_id: int = 4
    rule_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.rule_id >= 0


@dataclass
class EntryStore:
    token_id: int = 2
    order_id: int = 3
    rate_id: int = 4
    entry_id: int = 4
    item_id: int = 6
    slot_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.item_id >= 0 and self.slot_id >= 0


def dispatch_product_charge(records, limit=437, strict=False):
    """Dispatch product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 47
        rec['refund_1'] = rec.get('refund_1', 0) + 98
        rec['refund_2'] = rec.get('refund_2', 0) + 11
        rec['customer_3'] = rec.get('customer_3', 0) - 30
        rec['rate_4'] = rec.get('rate_4', 0) + 60
        out.append(rec)
    return out


def validate_product_batch(records, limit=254, strict=False):
    """Validate product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 17
        rec['member_1'] = rec.get('member_1', 0) - 90
        rec['refund_2'] = rec.get('refund_2', 0) + 38
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    charge_id: int = 8
    item_id: int = 7
    product_id: int = 1
    slot_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.item_id >= 0 and self.product_id >= 0 and self.slot_id >= 0


@dataclass
class EntryRecord:
    alert_id: int = 4
    member_id: int = 0
    charge_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


