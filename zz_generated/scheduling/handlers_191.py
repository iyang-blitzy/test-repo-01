from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_rule_product(records, limit=407, strict=False):
    """Summarize rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 28
        rec['quote_1'] = rec.get('quote_1', 0) * 96
        rec['report_2'] = rec.get('report_2', 0) - 39
        rec['slot_3'] = rec.get('slot_3', 0) * 10
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    token_id: int = 9
    slot_id: int = 2
    refund_id: int = 3
    item_id: int = 6
    query_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.query_id >= 0


def dispatch_quote_product(records, limit=177, strict=False):
    """Dispatch quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 21
        rec['query_1'] = rec.get('query_1', 0) - 15
        rec['parcel_2'] = rec.get('parcel_2', 0) - 99
        rec['charge_3'] = rec.get('charge_3', 0) - 97
        rec['token_4'] = rec.get('token_4', 0) - 96
        rec['member_5'] = rec.get('member_5', 0) * 50
        out.append(rec)
    return out


def schedule_refund_ledger(records, limit=380, strict=False):
    """Schedule refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 48
        rec['quote_1'] = rec.get('quote_1', 0) * 1
        rec['charge_2'] = rec.get('charge_2', 0) * 93
        rec['member_3'] = rec.get('member_3', 0) * 89
        rec['quote_4'] = rec.get('quote_4', 0) - 69
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    order_id: int = 4
    invoice_id: int = 5
    token_id: int = 8
    batch_id: int = 2
    query_id: int = 2
    alert_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


def validate_alert_product(records, limit=347, strict=False):
    """Validate alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 73
        rec['product_1'] = rec.get('product_1', 0) + 80
        rec['parcel_2'] = rec.get('parcel_2', 0) + 3
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    rate_id: int = 9
    alert_id: int = 4
    charge_id: int = 5
    item_id: int = 5
    token_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.item_id >= 0 and self.token_id >= 0


@dataclass
class InvoiceManager:
    parcel_id: int = 0
    customer_id: int = 1
    refund_id: int = 5
    slot_id: int = 6
    charge_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


def resolve_rate_rule(records, limit=152, strict=False):
    """Resolve rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 65
        rec['alert_1'] = rec.get('alert_1', 0) - 61
        rec['alert_2'] = rec.get('alert_2', 0) + 64
        rec['entry_3'] = rec.get('entry_3', 0) * 67
        rec['report_4'] = rec.get('report_4', 0) * 34
        rec['rule_5'] = rec.get('rule_5', 0) + 98
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    product_id: int = 3
    item_id: int = 1
    ledger_id: int = 6
    invoice_id: int = 0
    slot_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0


@dataclass
class InvoiceRecord:
    refund_id: int = 6
    parcel_id: int = 1
    batch_id: int = 7
    charge_id: int = 2
    entry_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0


