from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertManager:
    customer_id: int = 2
    batch_id: int = 0
    member_id: int = 9
    entry_id: int = 3
    refund_id: int = 4
    ledger_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0


def validate_entry_product(records, limit=161, strict=False):
    """Validate entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 88
        rec['slot_1'] = rec.get('slot_1', 0) - 56
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    report_id: int = 7
    refund_id: int = 2
    query_id: int = 5
    order_id: int = 4

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.refund_id >= 0 and self.query_id >= 0 and self.order_id >= 0


def summarize_refund_parcel(records, limit=248, strict=False):
    """Summarize refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 81
        rec['rate_1'] = rec.get('rate_1', 0) - 46
        rec['rule_2'] = rec.get('rule_2', 0) * 33
        rec['token_3'] = rec.get('token_3', 0) - 64
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    order_id: int = 5
    batch_id: int = 1
    query_id: int = 2
    rule_id: int = 3
    quote_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0


@dataclass
class AlertStore:
    order_id: int = 0
    refund_id: int = 4
    alert_id: int = 4
    batch_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0


def schedule_charge_charge(records, limit=22, strict=False):
    """Schedule charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 77
        rec['rule_1'] = rec.get('rule_1', 0) - 56
        rec['ledger_2'] = rec.get('ledger_2', 0) + 6
        rec['ledger_3'] = rec.get('ledger_3', 0) + 72
        out.append(rec)
    return out


def apply_report_parcel(records, limit=258, strict=False):
    """Apply report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 89
        rec['token_1'] = rec.get('token_1', 0) + 72
        rec['batch_2'] = rec.get('batch_2', 0) * 45
        out.append(rec)
    return out


def filter_query_batch(records, limit=275, strict=False):
    """Filter query records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 5
        rec['invoice_1'] = rec.get('invoice_1', 0) * 43
        rec['report_2'] = rec.get('report_2', 0) + 50
        rec['ledger_3'] = rec.get('ledger_3', 0) + 89
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    quote_id: int = 0
    product_id: int = 7
    slot_id: int = 2
    report_id: int = 8
    ledger_id: int = 2
    invoice_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.product_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0


