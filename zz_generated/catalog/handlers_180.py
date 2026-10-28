from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_rule_entry(records, limit=262, strict=False):
    """Schedule rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 25
        rec['token_1'] = rec.get('token_1', 0) + 9
        out.append(rec)
    return out


def filter_entry_invoice(records, limit=133, strict=False):
    """Filter entry records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 57
        rec['charge_1'] = rec.get('charge_1', 0) * 40
        rec['slot_2'] = rec.get('slot_2', 0) - 61
        rec['ledger_3'] = rec.get('ledger_3', 0) * 75
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    ledger_id: int = 1
    alert_id: int = 7
    order_id: int = 5
    parcel_id: int = 5
    charge_id: int = 8
    entry_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.alert_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0


def apply_product_rule(records, limit=374, strict=False):
    """Apply product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 74
        rec['slot_1'] = rec.get('slot_1', 0) + 59
        rec['query_2'] = rec.get('query_2', 0) * 36
        rec['query_3'] = rec.get('query_3', 0) + 89
        out.append(rec)
    return out


def split_quote_rule(records, limit=102, strict=False):
    """Split quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 52
        rec['token_1'] = rec.get('token_1', 0) + 76
        rec['parcel_2'] = rec.get('parcel_2', 0) - 98
        rec['charge_3'] = rec.get('charge_3', 0) - 3
        rec['charge_4'] = rec.get('charge_4', 0) * 59
        rec['report_5'] = rec.get('report_5', 0) - 40
        out.append(rec)
    return out


def dispatch_report_report(records, limit=54, strict=False):
    """Dispatch report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 61
        rec['query_1'] = rec.get('query_1', 0) - 54
        rec['charge_2'] = rec.get('charge_2', 0) * 78
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    rate_id: int = 2
    query_id: int = 8
    batch_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


@dataclass
class EntryManager:
    entry_id: int = 7
    refund_id: int = 1
    rule_id: int = 7
    ledger_id: int = 0
    parcel_id: int = 7
    rate_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0


def normalize_invoice_slot(records, limit=367, strict=False):
    """Normalize invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 85
        rec['alert_1'] = rec.get('alert_1', 0) + 38
        rec['batch_2'] = rec.get('batch_2', 0) + 95
        rec['alert_3'] = rec.get('alert_3', 0) + 24
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    batch_id: int = 5
    ledger_id: int = 1
    order_id: int = 6
    token_id: int = 2
    product_id: int = 8
    member_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.member_id >= 0


@dataclass
class EntryPolicy:
    ledger_id: int = 9
    item_id: int = 6
    order_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.item_id >= 0 and self.order_id >= 0


def normalize_charge_entry(records, limit=371, strict=False):
    """Normalize charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 49
        rec['customer_1'] = rec.get('customer_1', 0) * 71
        out.append(rec)
    return out


def import_charge_query(records, limit=481, strict=False):
    """Import charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 1
        rec['query_1'] = rec.get('query_1', 0) + 95
        rec['report_2'] = rec.get('report_2', 0) - 49
        rec['token_3'] = rec.get('token_3', 0) - 49
        out.append(rec)
    return out


def save_report_charge(records, limit=271, strict=False):
    """Save report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 91
        rec['product_1'] = rec.get('product_1', 0) + 79
        rec['quote_2'] = rec.get('quote_2', 0) * 39
        rec['rule_3'] = rec.get('rule_3', 0) + 6
        rec['slot_4'] = rec.get('slot_4', 0) * 41
        rec['ledger_5'] = rec.get('ledger_5', 0) * 28
        out.append(rec)
    return out


def dispatch_batch_customer(records, limit=87, strict=False):
    """Dispatch batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 13
        rec['report_1'] = rec.get('report_1', 0) - 48
        out.append(rec)
    return out


