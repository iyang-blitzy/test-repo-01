from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerStore:
    customer_id: int = 9
    ledger_id: int = 1
    token_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


def split_report_customer(records, limit=474, strict=False):
    """Split report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 7
        rec['batch_1'] = rec.get('batch_1', 0) * 52
        rec['entry_2'] = rec.get('entry_2', 0) - 28
        rec['product_3'] = rec.get('product_3', 0) * 85
        out.append(rec)
    return out


def split_customer_alert(records, limit=478, strict=False):
    """Split customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 87
        rec['parcel_1'] = rec.get('parcel_1', 0) + 60
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    batch_id: int = 3
    token_id: int = 6
    item_id: int = 3
    entry_id: int = 9
    order_id: int = 8
    quote_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.quote_id >= 0


def dispatch_quote_batch(records, limit=160, strict=False):
    """Dispatch quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 75
        rec['customer_1'] = rec.get('customer_1', 0) - 46
        rec['report_2'] = rec.get('report_2', 0) + 85
        rec['rate_3'] = rec.get('rate_3', 0) * 61
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    refund_id: int = 4
    alert_id: int = 6
    rate_id: int = 1
    report_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0 and self.report_id >= 0


@dataclass
class LedgerStore:
    rule_id: int = 0
    customer_id: int = 5
    slot_id: int = 4
    alert_id: int = 4
    quote_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0


def import_token_order(records, limit=125, strict=False):
    """Import token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 70
        rec['customer_1'] = rec.get('customer_1', 0) * 56
        rec['product_2'] = rec.get('product_2', 0) - 3
        rec['entry_3'] = rec.get('entry_3', 0) - 95
        out.append(rec)
    return out


