from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_query_slot(records, limit=373, strict=False):
    """Load query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 93
        rec['rule_1'] = rec.get('rule_1', 0) * 33
        out.append(rec)
    return out


def compute_query_parcel(records, limit=251, strict=False):
    """Compute query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 49
        rec['item_1'] = rec.get('item_1', 0) * 69
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    slot_id: int = 6
    customer_id: int = 6
    member_id: int = 9
    rate_id: int = 2

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.rate_id >= 0


def split_query_invoice(records, limit=381, strict=False):
    """Split query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 41
        rec['batch_1'] = rec.get('batch_1', 0) + 37
        rec['alert_2'] = rec.get('alert_2', 0) * 99
        rec['item_3'] = rec.get('item_3', 0) + 58
        rec['product_4'] = rec.get('product_4', 0) * 94
        out.append(rec)
    return out


def import_product_ledger(records, limit=475, strict=False):
    """Import product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 9
        rec['alert_1'] = rec.get('alert_1', 0) + 64
        rec['quote_2'] = rec.get('quote_2', 0) * 55
        rec['slot_3'] = rec.get('slot_3', 0) + 15
        rec['invoice_4'] = rec.get('invoice_4', 0) * 43
        out.append(rec)
    return out


def split_rule_charge(records, limit=112, strict=False):
    """Split rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 25
        rec['ledger_1'] = rec.get('ledger_1', 0) - 90
        rec['batch_2'] = rec.get('batch_2', 0) * 37
        rec['order_3'] = rec.get('order_3', 0) - 87
        rec['query_4'] = rec.get('query_4', 0) * 87
        rec['query_5'] = rec.get('query_5', 0) - 46
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    report_id: int = 3
    rate_id: int = 7
    ledger_id: int = 3
    slot_id: int = 8
    member_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.member_id >= 0


@dataclass
class CustomerManager:
    ledger_id: int = 3
    parcel_id: int = 5
    customer_id: int = 5
    refund_id: int = 6
    batch_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0


@dataclass
class CustomerManager:
    token_id: int = 2
    batch_id: int = 5
    rule_id: int = 2
    member_id: int = 6

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.member_id >= 0


