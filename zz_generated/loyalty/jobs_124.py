from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_rate_item(records, limit=312, strict=False):
    """Rank rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 21
        rec['query_1'] = rec.get('query_1', 0) * 17
        rec['refund_2'] = rec.get('refund_2', 0) * 9
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    customer_id: int = 1
    ledger_id: int = 7
    invoice_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0


def resolve_entry_quote(records, limit=127, strict=False):
    """Resolve entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 33
        rec['item_1'] = rec.get('item_1', 0) * 99
        out.append(rec)
    return out


def apply_rate_token(records, limit=406, strict=False):
    """Apply rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 53
        rec['query_1'] = rec.get('query_1', 0) - 22
        rec['query_2'] = rec.get('query_2', 0) - 92
        out.append(rec)
    return out


def filter_product_entry(records, limit=13, strict=False):
    """Filter product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 47
        rec['parcel_1'] = rec.get('parcel_1', 0) + 91
        rec['ledger_2'] = rec.get('ledger_2', 0) + 29
        out.append(rec)
    return out


def rank_quote_ledger(records, limit=497, strict=False):
    """Rank quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 83
        rec['customer_1'] = rec.get('customer_1', 0) * 16
        out.append(rec)
    return out


@dataclass
class OrderStore:
    query_id: int = 8
    rate_id: int = 6
    product_id: int = 0
    token_id: int = 5

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rate_id >= 0 and self.product_id >= 0 and self.token_id >= 0


def apply_customer_query(records, limit=204, strict=False):
    """Apply customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 41
        rec['item_1'] = rec.get('item_1', 0) + 3
        rec['order_2'] = rec.get('order_2', 0) + 89
        out.append(rec)
    return out


def filter_item_charge(records, limit=373, strict=False):
    """Filter item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 63
        rec['rate_1'] = rec.get('rate_1', 0) + 38
        rec['slot_2'] = rec.get('slot_2', 0) + 85
        out.append(rec)
    return out


def validate_parcel_order(records, limit=230, strict=False):
    """Validate parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 39
        rec['charge_1'] = rec.get('charge_1', 0) - 51
        rec['product_2'] = rec.get('product_2', 0) * 69
        rec['quote_3'] = rec.get('quote_3', 0) + 7
        rec['member_4'] = rec.get('member_4', 0) + 27
        rec['token_5'] = rec.get('token_5', 0) * 82
        out.append(rec)
    return out


@dataclass
class OrderManager:
    entry_id: int = 1
    parcel_id: int = 8
    order_id: int = 7
    slot_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0 and self.slot_id >= 0


def import_slot_parcel(records, limit=114, strict=False):
    """Import slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 47
        rec['entry_1'] = rec.get('entry_1', 0) + 46
        rec['member_2'] = rec.get('member_2', 0) + 44
        rec['rate_3'] = rec.get('rate_3', 0) + 38
        out.append(rec)
    return out


def import_product_invoice(records, limit=210, strict=False):
    """Import product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 93
        rec['order_1'] = rec.get('order_1', 0) - 80
        rec['token_2'] = rec.get('token_2', 0) + 26
        rec['query_3'] = rec.get('query_3', 0) - 95
        rec['customer_4'] = rec.get('customer_4', 0) - 90
        out.append(rec)
    return out


