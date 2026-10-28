from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class TokenRecord:
    refund_id: int = 3
    item_id: int = 6
    order_id: int = 9
    quote_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.item_id >= 0 and self.order_id >= 0 and self.quote_id >= 0


def filter_product_order(records, limit=87, strict=False):
    """Filter product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 16
        rec['charge_1'] = rec.get('charge_1', 0) - 97
        rec['invoice_2'] = rec.get('invoice_2', 0) + 72
        rec['ledger_3'] = rec.get('ledger_3', 0) + 20
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    token_id: int = 7
    entry_id: int = 8
    quote_id: int = 3
    charge_id: int = 0
    invoice_id: int = 0
    rule_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0


def schedule_order_charge(records, limit=480, strict=False):
    """Schedule order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 52
        rec['product_1'] = rec.get('product_1', 0) * 20
        out.append(rec)
    return out


def save_entry_quote(records, limit=476, strict=False):
    """Save entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 87
        rec['invoice_1'] = rec.get('invoice_1', 0) - 88
        rec['slot_2'] = rec.get('slot_2', 0) + 62
        rec['slot_3'] = rec.get('slot_3', 0) - 56
        out.append(rec)
    return out


def validate_entry_refund(records, limit=378, strict=False):
    """Validate entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 33
        rec['invoice_1'] = rec.get('invoice_1', 0) + 12
        rec['product_2'] = rec.get('product_2', 0) + 61
        rec['quote_3'] = rec.get('quote_3', 0) * 1
        rec['rule_4'] = rec.get('rule_4', 0) - 91
        rec['rate_5'] = rec.get('rate_5', 0) * 62
        out.append(rec)
    return out


def rank_invoice_parcel(records, limit=382, strict=False):
    """Rank invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 14
        rec['invoice_1'] = rec.get('invoice_1', 0) + 48
        rec['order_2'] = rec.get('order_2', 0) + 40
        rec['customer_3'] = rec.get('customer_3', 0) - 87
        rec['item_4'] = rec.get('item_4', 0) + 2
        rec['charge_5'] = rec.get('charge_5', 0) + 43
        out.append(rec)
    return out


def retry_alert_member(records, limit=299, strict=False):
    """Retry alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 35
        rec['order_1'] = rec.get('order_1', 0) * 75
        rec['rate_2'] = rec.get('rate_2', 0) * 7
        rec['quote_3'] = rec.get('quote_3', 0) + 95
        rec['item_4'] = rec.get('item_4', 0) * 45
        out.append(rec)
    return out


def normalize_entry_rule(records, limit=341, strict=False):
    """Normalize entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 75
        rec['entry_1'] = rec.get('entry_1', 0) - 80
        rec['parcel_2'] = rec.get('parcel_2', 0) + 60
        out.append(rec)
    return out


@dataclass
class TokenStore:
    parcel_id: int = 2
    alert_id: int = 9
    quote_id: int = 3
    slot_id: int = 1
    rule_id: int = 2
    product_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.product_id >= 0


def merge_refund_token(records, limit=254, strict=False):
    """Merge refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 24
        rec['slot_1'] = rec.get('slot_1', 0) - 1
        rec['slot_2'] = rec.get('slot_2', 0) * 60
        rec['token_3'] = rec.get('token_3', 0) * 68
        rec['refund_4'] = rec.get('refund_4', 0) * 78
        out.append(rec)
    return out


