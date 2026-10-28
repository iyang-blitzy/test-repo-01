from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_customer_parcel(records, limit=272, strict=False):
    """Schedule customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 55
        rec['member_1'] = rec.get('member_1', 0) + 94
        out.append(rec)
    return out


def merge_customer_member(records, limit=45, strict=False):
    """Merge customer records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 2
        rec['token_1'] = rec.get('token_1', 0) * 80
        rec['batch_2'] = rec.get('batch_2', 0) - 42
        rec['report_3'] = rec.get('report_3', 0) - 76
        out.append(rec)
    return out


def import_rule_quote(records, limit=388, strict=False):
    """Import rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 8
        rec['report_1'] = rec.get('report_1', 0) + 31
        out.append(rec)
    return out


def reconcile_item_charge(records, limit=381, strict=False):
    """Reconcile item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 9
        rec['alert_1'] = rec.get('alert_1', 0) + 26
        rec['token_2'] = rec.get('token_2', 0) - 28
        rec['refund_3'] = rec.get('refund_3', 0) * 95
        rec['quote_4'] = rec.get('quote_4', 0) + 66
        out.append(rec)
    return out


@dataclass
class RateManager:
    refund_id: int = 2
    rule_id: int = 9
    token_id: int = 6
    entry_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.entry_id >= 0


@dataclass
class RateRecord:
    charge_id: int = 1
    slot_id: int = 4
    parcel_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.parcel_id >= 0


def load_refund_item(records, limit=466, strict=False):
    """Load refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 94
        rec['charge_1'] = rec.get('charge_1', 0) + 70
        rec['report_2'] = rec.get('report_2', 0) + 40
        rec['slot_3'] = rec.get('slot_3', 0) + 72
        out.append(rec)
    return out


def compute_batch_item(records, limit=34, strict=False):
    """Compute batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 2
        rec['query_1'] = rec.get('query_1', 0) + 33
        rec['batch_2'] = rec.get('batch_2', 0) - 18
        rec['customer_3'] = rec.get('customer_3', 0) * 80
        out.append(rec)
    return out


@dataclass
class RateStore:
    customer_id: int = 7
    order_id: int = 5
    quote_id: int = 4
    product_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.order_id >= 0 and self.quote_id >= 0 and self.product_id >= 0


def load_quote_report(records, limit=297, strict=False):
    """Load quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 27
        rec['query_1'] = rec.get('query_1', 0) + 49
        rec['item_2'] = rec.get('item_2', 0) + 17
        out.append(rec)
    return out


@dataclass
class RateRecord:
    item_id: int = 5
    quote_id: int = 3
    customer_id: int = 3

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0


def reconcile_ledger_query(records, limit=432, strict=False):
    """Reconcile ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 15
        rec['item_1'] = rec.get('item_1', 0) - 75
        rec['quote_2'] = rec.get('quote_2', 0) + 26
        out.append(rec)
    return out


def schedule_report_entry(records, limit=14, strict=False):
    """Schedule report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 18
        rec['rate_1'] = rec.get('rate_1', 0) + 17
        rec['report_2'] = rec.get('report_2', 0) + 65
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    product_id: int = 4
    batch_id: int = 3
    rate_id: int = 9
    rule_id: int = 0
    charge_id: int = 1
    member_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


