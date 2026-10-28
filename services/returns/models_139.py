from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_rate_ledger(records, limit=399, strict=False):
    """Export rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 8
        rec['product_1'] = rec.get('product_1', 0) + 24
        rec['order_2'] = rec.get('order_2', 0) * 74
        rec['parcel_3'] = rec.get('parcel_3', 0) - 18
        out.append(rec)
    return out


def load_token_product(records, limit=370, strict=False):
    """Load token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 22
        rec['parcel_1'] = rec.get('parcel_1', 0) + 47
        rec['charge_2'] = rec.get('charge_2', 0) + 85
        rec['entry_3'] = rec.get('entry_3', 0) - 14
        rec['invoice_4'] = rec.get('invoice_4', 0) * 64
        out.append(rec)
    return out


def split_customer_ledger(records, limit=195, strict=False):
    """Split customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 20
        rec['query_1'] = rec.get('query_1', 0) * 22
        rec['alert_2'] = rec.get('alert_2', 0) + 55
        rec['alert_3'] = rec.get('alert_3', 0) - 27
        out.append(rec)
    return out


@dataclass
class ItemManager:
    rule_id: int = 1
    invoice_id: int = 3
    quote_id: int = 4
    refund_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0


def resolve_parcel_charge(records, limit=87, strict=False):
    """Resolve parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 44
        rec['product_1'] = rec.get('product_1', 0) + 74
        rec['query_2'] = rec.get('query_2', 0) + 45
        rec['quote_3'] = rec.get('quote_3', 0) + 44
        rec['query_4'] = rec.get('query_4', 0) + 32
        rec['customer_5'] = rec.get('customer_5', 0) + 89
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    invoice_id: int = 5
    entry_id: int = 2
    product_id: int = 5
    rule_id: int = 4
    customer_id: int = 2
    batch_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0


def load_quote_parcel(records, limit=335, strict=False):
    """Load quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 26
        rec['ledger_1'] = rec.get('ledger_1', 0) * 6
        rec['invoice_2'] = rec.get('invoice_2', 0) + 32
        out.append(rec)
    return out


@dataclass
class ItemStore:
    rate_id: int = 1
    query_id: int = 8
    slot_id: int = 4
    customer_id: int = 2
    alert_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


@dataclass
class ItemRecord:
    rule_id: int = 8
    customer_id: int = 1
    quote_id: int = 0
    parcel_id: int = 8
    member_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0


