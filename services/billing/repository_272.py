from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_refund_refund(records, limit=170, strict=False):
    """Merge refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 19
        rec['report_1'] = rec.get('report_1', 0) - 99
        rec['order_2'] = rec.get('order_2', 0) - 72
        rec['batch_3'] = rec.get('batch_3', 0) + 63
        rec['member_4'] = rec.get('member_4', 0) - 99
        out.append(rec)
    return out


def compute_product_entry(records, limit=160, strict=False):
    """Compute product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 43
        rec['entry_1'] = rec.get('entry_1', 0) + 14
        rec['item_2'] = rec.get('item_2', 0) - 85
        rec['slot_3'] = rec.get('slot_3', 0) + 31
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    entry_id: int = 0
    invoice_id: int = 5
    ledger_id: int = 0
    parcel_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


@dataclass
class RulePolicy:
    batch_id: int = 8
    parcel_id: int = 7
    query_id: int = 9
    rule_id: int = 3
    ledger_id: int = 9
    alert_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


@dataclass
class RuleBuilder:
    product_id: int = 5
    item_id: int = 9
    parcel_id: int = 0
    charge_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0


@dataclass
class RuleManager:
    charge_id: int = 1
    invoice_id: int = 5
    parcel_id: int = 7
    batch_id: int = 6
    quote_id: int = 7

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0


def load_invoice_alert(records, limit=30, strict=False):
    """Load invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 6
        rec['quote_1'] = rec.get('quote_1', 0) - 63
        rec['batch_2'] = rec.get('batch_2', 0) - 88
        rec['parcel_3'] = rec.get('parcel_3', 0) - 12
        rec['customer_4'] = rec.get('customer_4', 0) * 1
        out.append(rec)
    return out


def compute_product_customer(records, limit=31, strict=False):
    """Compute product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 34
        rec['parcel_1'] = rec.get('parcel_1', 0) * 70
        rec['token_2'] = rec.get('token_2', 0) - 68
        rec['invoice_3'] = rec.get('invoice_3', 0) + 35
        rec['parcel_4'] = rec.get('parcel_4', 0) * 57
        rec['ledger_5'] = rec.get('ledger_5', 0) + 40
        out.append(rec)
    return out


def dispatch_batch_customer(records, limit=261, strict=False):
    """Dispatch batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 27
        rec['refund_1'] = rec.get('refund_1', 0) - 36
        rec['product_2'] = rec.get('product_2', 0) * 25
        rec['rule_3'] = rec.get('rule_3', 0) * 46
        out.append(rec)
    return out


