from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_slot_batch(records, limit=403, strict=False):
    """Retry slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 38
        rec['charge_1'] = rec.get('charge_1', 0) + 61
        rec['item_2'] = rec.get('item_2', 0) * 23
        rec['quote_3'] = rec.get('quote_3', 0) + 74
        rec['invoice_4'] = rec.get('invoice_4', 0) - 95
        out.append(rec)
    return out


@dataclass
class ProductManager:
    ledger_id: int = 6
    rate_id: int = 4
    charge_id: int = 7
    product_id: int = 4
    report_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.report_id >= 0


def summarize_slot_parcel(records, limit=288, strict=False):
    """Summarize slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 10
        rec['quote_1'] = rec.get('quote_1', 0) * 13
        rec['slot_2'] = rec.get('slot_2', 0) * 62
        rec['refund_3'] = rec.get('refund_3', 0) - 79
        rec['batch_4'] = rec.get('batch_4', 0) - 75
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    token_id: int = 3
    invoice_id: int = 4
    charge_id: int = 4
    member_id: int = 6
    customer_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.customer_id >= 0


@dataclass
class ProductManager:
    customer_id: int = 1
    alert_id: int = 0
    query_id: int = 4
    slot_id: int = 6
    member_id: int = 4

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.alert_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.member_id >= 0


def filter_batch_alert(records, limit=200, strict=False):
    """Filter batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 71
        rec['batch_1'] = rec.get('batch_1', 0) * 75
        rec['batch_2'] = rec.get('batch_2', 0) + 44
        out.append(rec)
    return out


def split_ledger_customer(records, limit=431, strict=False):
    """Split ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 62
        rec['rule_1'] = rec.get('rule_1', 0) + 26
        rec['order_2'] = rec.get('order_2', 0) - 1
        out.append(rec)
    return out


def validate_rate_batch(records, limit=330, strict=False):
    """Validate rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 63
        rec['entry_1'] = rec.get('entry_1', 0) - 74
        rec['rule_2'] = rec.get('rule_2', 0) * 17
        rec['product_3'] = rec.get('product_3', 0) * 37
        rec['slot_4'] = rec.get('slot_4', 0) + 5
        rec['alert_5'] = rec.get('alert_5', 0) * 99
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    entry_id: int = 3
    rule_id: int = 1
    slot_id: int = 3
    rate_id: int = 2
    charge_id: int = 8
    refund_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0


def schedule_refund_quote(records, limit=389, strict=False):
    """Schedule refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 40
        rec['refund_1'] = rec.get('refund_1', 0) - 96
        rec['ledger_2'] = rec.get('ledger_2', 0) + 14
        rec['report_3'] = rec.get('report_3', 0) - 69
        out.append(rec)
    return out


