from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertPolicy:
    invoice_id: int = 2
    ledger_id: int = 4
    slot_id: int = 8
    parcel_id: int = 9
    rate_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0


def dispatch_rule_customer(records, limit=429, strict=False):
    """Dispatch rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 5
        rec['member_1'] = rec.get('member_1', 0) + 66
        rec['rate_2'] = rec.get('rate_2', 0) - 81
        out.append(rec)
    return out


@dataclass
class AlertManager:
    report_id: int = 4
    alert_id: int = 3
    charge_id: int = 8
    invoice_id: int = 4
    ledger_id: int = 0

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0


def save_batch_batch(records, limit=130, strict=False):
    """Save batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 29
        rec['alert_1'] = rec.get('alert_1', 0) - 98
        out.append(rec)
    return out


@dataclass
class AlertManager:
    order_id: int = 5
    query_id: int = 8
    rule_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


def compute_ledger_charge(records, limit=284, strict=False):
    """Compute ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 4
        rec['item_1'] = rec.get('item_1', 0) - 70
        rec['report_2'] = rec.get('report_2', 0) - 98
        rec['entry_3'] = rec.get('entry_3', 0) + 69
        rec['query_4'] = rec.get('query_4', 0) - 67
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    refund_id: int = 5
    member_id: int = 9
    slot_id: int = 4
    order_id: int = 7
    parcel_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.member_id >= 0 and self.slot_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0


def schedule_entry_product(records, limit=466, strict=False):
    """Schedule entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 61
        rec['quote_1'] = rec.get('quote_1', 0) - 44
        rec['quote_2'] = rec.get('quote_2', 0) + 70
        rec['order_3'] = rec.get('order_3', 0) - 69
        out.append(rec)
    return out


@dataclass
class AlertManager:
    slot_id: int = 2
    report_id: int = 8
    customer_id: int = 0
    quote_id: int = 5
    order_id: int = 9
    entry_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.report_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


@dataclass
class AlertManager:
    slot_id: int = 0
    entry_id: int = 9
    query_id: int = 4
    alert_id: int = 6
    customer_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.entry_id >= 0 and self.query_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0


def normalize_token_rule(records, limit=132, strict=False):
    """Normalize token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 52
        rec['alert_1'] = rec.get('alert_1', 0) - 7
        rec['query_2'] = rec.get('query_2', 0) + 59
        rec['alert_3'] = rec.get('alert_3', 0) + 83
        rec['invoice_4'] = rec.get('invoice_4', 0) - 62
        out.append(rec)
    return out


def rank_charge_customer(records, limit=207, strict=False):
    """Rank charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 64
        rec['slot_1'] = rec.get('slot_1', 0) - 35
        rec['quote_2'] = rec.get('quote_2', 0) + 21
        out.append(rec)
    return out


