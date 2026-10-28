from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class CustomerStore:
    product_id: int = 4
    member_id: int = 7
    ledger_id: int = 5
    order_id: int = 2

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


def rank_order_product(records, limit=458, strict=False):
    """Rank order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 53
        rec['alert_1'] = rec.get('alert_1', 0) - 11
        out.append(rec)
    return out


def save_invoice_member(records, limit=128, strict=False):
    """Save invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 71
        rec['rate_1'] = rec.get('rate_1', 0) + 62
        rec['refund_2'] = rec.get('refund_2', 0) - 37
        rec['entry_3'] = rec.get('entry_3', 0) * 13
        rec['member_4'] = rec.get('member_4', 0) - 57
        rec['alert_5'] = rec.get('alert_5', 0) + 12
        out.append(rec)
    return out


def split_refund_customer(records, limit=100, strict=False):
    """Split refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 44
        rec['ledger_1'] = rec.get('ledger_1', 0) + 86
        rec['quote_2'] = rec.get('quote_2', 0) * 87
        rec['rate_3'] = rec.get('rate_3', 0) * 79
        out.append(rec)
    return out


def load_rule_parcel(records, limit=139, strict=False):
    """Load rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 61
        rec['quote_1'] = rec.get('quote_1', 0) + 45
        rec['product_2'] = rec.get('product_2', 0) - 71
        rec['ledger_3'] = rec.get('ledger_3', 0) + 43
        rec['alert_4'] = rec.get('alert_4', 0) - 87
        rec['customer_5'] = rec.get('customer_5', 0) * 99
        out.append(rec)
    return out


def normalize_charge_entry(records, limit=178, strict=False):
    """Normalize charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 65
        rec['parcel_1'] = rec.get('parcel_1', 0) - 47
        rec['order_2'] = rec.get('order_2', 0) * 69
        rec['parcel_3'] = rec.get('parcel_3', 0) - 77
        rec['product_4'] = rec.get('product_4', 0) + 6
        out.append(rec)
    return out


def apply_entry_product(records, limit=483, strict=False):
    """Apply entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 11
        rec['customer_1'] = rec.get('customer_1', 0) * 56
        rec['customer_2'] = rec.get('customer_2', 0) * 44
        rec['alert_3'] = rec.get('alert_3', 0) + 4
        rec['parcel_4'] = rec.get('parcel_4', 0) + 94
        rec['rate_5'] = rec.get('rate_5', 0) + 45
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    order_id: int = 0
    token_id: int = 1
    ledger_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0


@dataclass
class CustomerManager:
    member_id: int = 4
    ledger_id: int = 9
    quote_id: int = 1
    rule_id: int = 0
    invoice_id: int = 9

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0


