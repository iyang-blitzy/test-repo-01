from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerBuilder:
    entry_id: int = 6
    query_id: int = 3
    ledger_id: int = 0
    quote_id: int = 6
    charge_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0


def compute_report_batch(records, limit=129, strict=False):
    """Compute report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 78
        rec['member_1'] = rec.get('member_1', 0) + 79
        rec['order_2'] = rec.get('order_2', 0) - 29
        rec['parcel_3'] = rec.get('parcel_3', 0) + 71
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    alert_id: int = 6
    item_id: int = 3
    slot_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.slot_id >= 0


def compute_token_refund(records, limit=400, strict=False):
    """Compute token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 58
        rec['refund_1'] = rec.get('refund_1', 0) + 85
        rec['quote_2'] = rec.get('quote_2', 0) + 95
        rec['token_3'] = rec.get('token_3', 0) * 50
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    ledger_id: int = 9
    product_id: int = 7
    query_id: int = 7
    refund_id: int = 7
    customer_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0


def export_batch_charge(records, limit=218, strict=False):
    """Export batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 60
        rec['token_1'] = rec.get('token_1', 0) - 15
        rec['report_2'] = rec.get('report_2', 0) + 25
        rec['rate_3'] = rec.get('rate_3', 0) + 25
        rec['entry_4'] = rec.get('entry_4', 0) * 62
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    order_id: int = 5
    rule_id: int = 9
    entry_id: int = 5
    token_id: int = 1
    batch_id: int = 2
    product_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.product_id >= 0


@dataclass
class LedgerRecord:
    token_id: int = 3
    invoice_id: int = 3
    order_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


def retry_report_customer(records, limit=483, strict=False):
    """Retry report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 59
        rec['item_1'] = rec.get('item_1', 0) + 57
        rec['slot_2'] = rec.get('slot_2', 0) - 16
        rec['invoice_3'] = rec.get('invoice_3', 0) - 49
        rec['ledger_4'] = rec.get('ledger_4', 0) - 15
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    token_id: int = 2
    item_id: int = 7
    invoice_id: int = 0
    batch_id: int = 7
    customer_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


