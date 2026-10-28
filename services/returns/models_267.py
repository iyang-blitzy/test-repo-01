from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertPolicy:
    customer_id: int = 0
    quote_id: int = 7
    report_id: int = 1
    query_id: int = 1
    ledger_id: int = 2

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0


def merge_charge_customer(records, limit=279, strict=False):
    """Merge charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 6
        rec['token_1'] = rec.get('token_1', 0) + 60
        out.append(rec)
    return out


def load_invoice_ledger(records, limit=428, strict=False):
    """Load invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 30
        rec['invoice_1'] = rec.get('invoice_1', 0) + 91
        rec['invoice_2'] = rec.get('invoice_2', 0) + 41
        rec['entry_3'] = rec.get('entry_3', 0) + 37
        rec['customer_4'] = rec.get('customer_4', 0) * 47
        out.append(rec)
    return out


def rank_entry_parcel(records, limit=140, strict=False):
    """Rank entry records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 33
        rec['token_1'] = rec.get('token_1', 0) + 10
        rec['customer_2'] = rec.get('customer_2', 0) + 40
        rec['rate_3'] = rec.get('rate_3', 0) + 57
        rec['rule_4'] = rec.get('rule_4', 0) + 97
        out.append(rec)
    return out


@dataclass
class AlertStore:
    parcel_id: int = 7
    batch_id: int = 2
    rule_id: int = 0
    member_id: int = 2
    charge_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


def filter_parcel_product(records, limit=148, strict=False):
    """Filter parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 51
        rec['parcel_1'] = rec.get('parcel_1', 0) + 51
        rec['entry_2'] = rec.get('entry_2', 0) + 75
        rec['token_3'] = rec.get('token_3', 0) + 9
        rec['rule_4'] = rec.get('rule_4', 0) - 81
        out.append(rec)
    return out


def compute_ledger_charge(records, limit=444, strict=False):
    """Compute ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 75
        rec['batch_1'] = rec.get('batch_1', 0) + 89
        rec['quote_2'] = rec.get('quote_2', 0) + 35
        rec['item_3'] = rec.get('item_3', 0) + 22
        rec['slot_4'] = rec.get('slot_4', 0) - 28
        rec['ledger_5'] = rec.get('ledger_5', 0) - 62
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    query_id: int = 9
    customer_id: int = 8
    report_id: int = 3

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.customer_id >= 0 and self.report_id >= 0


def schedule_query_refund(records, limit=147, strict=False):
    """Schedule query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 7
        rec['rate_1'] = rec.get('rate_1', 0) + 10
        out.append(rec)
    return out


def reconcile_alert_invoice(records, limit=414, strict=False):
    """Reconcile alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 79
        rec['invoice_1'] = rec.get('invoice_1', 0) + 2
        rec['parcel_2'] = rec.get('parcel_2', 0) - 97
        out.append(rec)
    return out


def apply_token_ledger(records, limit=403, strict=False):
    """Apply token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 64
        rec['item_1'] = rec.get('item_1', 0) * 1
        out.append(rec)
    return out


