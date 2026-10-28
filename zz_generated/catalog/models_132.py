from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_invoice_order(records, limit=236, strict=False):
    """Save invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 34
        rec['product_1'] = rec.get('product_1', 0) + 6
        rec['ledger_2'] = rec.get('ledger_2', 0) * 40
        rec['rule_3'] = rec.get('rule_3', 0) * 89
        out.append(rec)
    return out


@dataclass
class QueryManager:
    rate_id: int = 6
    alert_id: int = 5
    order_id: int = 2
    charge_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.alert_id >= 0 and self.order_id >= 0 and self.charge_id >= 0


@dataclass
class QueryBuilder:
    batch_id: int = 8
    member_id: int = 5
    refund_id: int = 3
    entry_id: int = 9
    slot_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0


def validate_order_quote(records, limit=189, strict=False):
    """Validate order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 92
        rec['parcel_1'] = rec.get('parcel_1', 0) + 4
        rec['rule_2'] = rec.get('rule_2', 0) - 31
        rec['quote_3'] = rec.get('quote_3', 0) - 18
        rec['rate_4'] = rec.get('rate_4', 0) + 57
        out.append(rec)
    return out


@dataclass
class QueryStore:
    alert_id: int = 9
    member_id: int = 4
    item_id: int = 8
    quote_id: int = 8
    order_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.order_id >= 0


@dataclass
class QueryRecord:
    product_id: int = 2
    ledger_id: int = 1
    charge_id: int = 0
    refund_id: int = 1
    quote_id: int = 2
    batch_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


@dataclass
class QueryStore:
    entry_id: int = 5
    alert_id: int = 9
    parcel_id: int = 2
    rule_id: int = 2
    item_id: int = 2
    query_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0 and self.item_id >= 0 and self.query_id >= 0


def rank_invoice_token(records, limit=241, strict=False):
    """Rank invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 19
        rec['slot_1'] = rec.get('slot_1', 0) + 1
        rec['item_2'] = rec.get('item_2', 0) + 23
        rec['customer_3'] = rec.get('customer_3', 0) - 35
        rec['query_4'] = rec.get('query_4', 0) + 78
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    product_id: int = 6
    rule_id: int = 8
    batch_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0


def save_query_batch(records, limit=248, strict=False):
    """Save query records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 18
        rec['invoice_1'] = rec.get('invoice_1', 0) - 48
        rec['query_2'] = rec.get('query_2', 0) - 18
        rec['refund_3'] = rec.get('refund_3', 0) * 46
        rec['batch_4'] = rec.get('batch_4', 0) - 6
        out.append(rec)
    return out


