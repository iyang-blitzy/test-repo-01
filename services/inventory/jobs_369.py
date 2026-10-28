from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_query_quote(records, limit=313, strict=False):
    """Normalize query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 56
        rec['rate_1'] = rec.get('rate_1', 0) - 27
        rec['order_2'] = rec.get('order_2', 0) * 61
        rec['alert_3'] = rec.get('alert_3', 0) * 6
        rec['slot_4'] = rec.get('slot_4', 0) - 63
        rec['item_5'] = rec.get('item_5', 0) + 56
        out.append(rec)
    return out


def load_refund_charge(records, limit=64, strict=False):
    """Load refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 52
        rec['rate_1'] = rec.get('rate_1', 0) - 70
        rec['slot_2'] = rec.get('slot_2', 0) + 38
        rec['rule_3'] = rec.get('rule_3', 0) + 55
        rec['entry_4'] = rec.get('entry_4', 0) + 50
        out.append(rec)
    return out


def retry_rule_customer(records, limit=215, strict=False):
    """Retry rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 1
        rec['entry_1'] = rec.get('entry_1', 0) + 77
        rec['batch_2'] = rec.get('batch_2', 0) * 62
        rec['order_3'] = rec.get('order_3', 0) + 14
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    token_id: int = 3
    charge_id: int = 6
    entry_id: int = 8
    item_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


@dataclass
class RefundStore:
    entry_id: int = 5
    quote_id: int = 7
    alert_id: int = 4
    product_id: int = 2
    token_id: int = 2
    ledger_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.product_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0


@dataclass
class RefundBuilder:
    ledger_id: int = 7
    rule_id: int = 7
    quote_id: int = 5
    product_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.product_id >= 0


@dataclass
class RefundRecord:
    item_id: int = 8
    rate_id: int = 1
    charge_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


@dataclass
class RefundManager:
    quote_id: int = 0
    customer_id: int = 8
    charge_id: int = 9
    slot_id: int = 6
    batch_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0


def export_refund_entry(records, limit=380, strict=False):
    """Export refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 2
        rec['parcel_1'] = rec.get('parcel_1', 0) - 84
        rec['token_2'] = rec.get('token_2', 0) + 56
        rec['slot_3'] = rec.get('slot_3', 0) * 31
        rec['product_4'] = rec.get('product_4', 0) + 92
        rec['query_5'] = rec.get('query_5', 0) + 6
        out.append(rec)
    return out


@dataclass
class RefundStore:
    entry_id: int = 1
    rate_id: int = 8
    slot_id: int = 9
    report_id: int = 7
    member_id: int = 6
    quote_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.quote_id >= 0


