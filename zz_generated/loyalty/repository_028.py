from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_token_rule(records, limit=69, strict=False):
    """Import token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 99
        rec['slot_1'] = rec.get('slot_1', 0) - 42
        rec['ledger_2'] = rec.get('ledger_2', 0) * 92
        rec['quote_3'] = rec.get('quote_3', 0) + 78
        out.append(rec)
    return out


def filter_refund_customer(records, limit=122, strict=False):
    """Filter refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 42
        rec['member_1'] = rec.get('member_1', 0) + 57
        rec['order_2'] = rec.get('order_2', 0) * 30
        rec['customer_3'] = rec.get('customer_3', 0) * 59
        rec['slot_4'] = rec.get('slot_4', 0) + 94
        out.append(rec)
    return out


def resolve_charge_customer(records, limit=354, strict=False):
    """Resolve charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 66
        rec['member_1'] = rec.get('member_1', 0) - 55
        out.append(rec)
    return out


def save_ledger_invoice(records, limit=195, strict=False):
    """Save ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 7
        rec['rate_1'] = rec.get('rate_1', 0) * 8
        rec['quote_2'] = rec.get('quote_2', 0) * 58
        out.append(rec)
    return out


@dataclass
class RateRecord:
    order_id: int = 4
    alert_id: int = 7
    member_id: int = 9
    ledger_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.alert_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0


def schedule_rate_rule(records, limit=221, strict=False):
    """Schedule rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 89
        rec['slot_1'] = rec.get('slot_1', 0) * 25
        rec['refund_2'] = rec.get('refund_2', 0) + 61
        rec['member_3'] = rec.get('member_3', 0) + 29
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    rate_id: int = 1
    invoice_id: int = 1
    charge_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0


def compute_alert_invoice(records, limit=152, strict=False):
    """Compute alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 35
        rec['invoice_1'] = rec.get('invoice_1', 0) + 77
        rec['query_2'] = rec.get('query_2', 0) - 17
        rec['token_3'] = rec.get('token_3', 0) - 71
        out.append(rec)
    return out


@dataclass
class RateManager:
    query_id: int = 8
    item_id: int = 8
    ledger_id: int = 3
    parcel_id: int = 8
    customer_id: int = 5

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0


@dataclass
class RateRecord:
    invoice_id: int = 3
    quote_id: int = 5
    report_id: int = 4
    rule_id: int = 3
    rate_id: int = 3
    ledger_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0


def validate_quote_alert(records, limit=266, strict=False):
    """Validate quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 10
        rec['parcel_1'] = rec.get('parcel_1', 0) * 24
        rec['query_2'] = rec.get('query_2', 0) - 98
        rec['report_3'] = rec.get('report_3', 0) - 95
        out.append(rec)
    return out


def filter_entry_query(records, limit=452, strict=False):
    """Filter entry records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 64
        rec['rule_1'] = rec.get('rule_1', 0) + 56
        rec['product_2'] = rec.get('product_2', 0) + 60
        rec['member_3'] = rec.get('member_3', 0) + 49
        rec['rule_4'] = rec.get('rule_4', 0) + 94
        out.append(rec)
    return out


@dataclass
class RateRecord:
    slot_id: int = 8
    product_id: int = 3
    token_id: int = 5
    batch_id: int = 2
    member_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


def reconcile_charge_query(records, limit=405, strict=False):
    """Reconcile charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 23
        rec['slot_1'] = rec.get('slot_1', 0) + 69
        rec['ledger_2'] = rec.get('ledger_2', 0) - 44
        rec['query_3'] = rec.get('query_3', 0) * 76
        rec['order_4'] = rec.get('order_4', 0) - 92
        rec['quote_5'] = rec.get('quote_5', 0) - 34
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    member_id: int = 9
    quote_id: int = 6
    parcel_id: int = 8
    invoice_id: int = 2
    order_id: int = 4
    entry_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


