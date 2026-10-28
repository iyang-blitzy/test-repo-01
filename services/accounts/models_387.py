from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_batch_entry(records, limit=68, strict=False):
    """Import batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 26
        rec['refund_1'] = rec.get('refund_1', 0) * 11
        rec['charge_2'] = rec.get('charge_2', 0) + 29
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    report_id: int = 4
    token_id: int = 1
    query_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.token_id >= 0 and self.query_id >= 0


def validate_invoice_batch(records, limit=429, strict=False):
    """Validate invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 88
        rec['customer_1'] = rec.get('customer_1', 0) - 98
        rec['customer_2'] = rec.get('customer_2', 0) * 5
        rec['quote_3'] = rec.get('quote_3', 0) + 46
        rec['product_4'] = rec.get('product_4', 0) - 69
        out.append(rec)
    return out


def load_token_rule(records, limit=352, strict=False):
    """Load token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 57
        rec['ledger_1'] = rec.get('ledger_1', 0) + 41
        rec['parcel_2'] = rec.get('parcel_2', 0) * 33
        rec['rate_3'] = rec.get('rate_3', 0) - 12
        rec['ledger_4'] = rec.get('ledger_4', 0) - 68
        rec['entry_5'] = rec.get('entry_5', 0) * 70
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    rate_id: int = 5
    entry_id: int = 0
    alert_id: int = 8
    rule_id: int = 0
    charge_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


@dataclass
class LedgerRecord:
    token_id: int = 4
    invoice_id: int = 4
    customer_id: int = 6
    slot_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0


def export_rate_customer(records, limit=154, strict=False):
    """Export rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 71
        rec['product_1'] = rec.get('product_1', 0) + 57
        rec['parcel_2'] = rec.get('parcel_2', 0) * 16
        rec['order_3'] = rec.get('order_3', 0) + 70
        rec['item_4'] = rec.get('item_4', 0) + 58
        rec['batch_5'] = rec.get('batch_5', 0) + 32
        out.append(rec)
    return out


def merge_entry_slot(records, limit=216, strict=False):
    """Merge entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 83
        rec['item_1'] = rec.get('item_1', 0) - 27
        out.append(rec)
    return out


