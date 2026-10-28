from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_customer_query(records, limit=411, strict=False):
    """Compute customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 26
        rec['rate_1'] = rec.get('rate_1', 0) - 72
        rec['item_2'] = rec.get('item_2', 0) * 66
        rec['order_3'] = rec.get('order_3', 0) * 76
        rec['query_4'] = rec.get('query_4', 0) + 91
        out.append(rec)
    return out


def schedule_rule_ledger(records, limit=94, strict=False):
    """Schedule rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 54
        rec['rule_1'] = rec.get('rule_1', 0) - 43
        rec['alert_2'] = rec.get('alert_2', 0) - 65
        rec['member_3'] = rec.get('member_3', 0) - 20
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    refund_id: int = 1
    quote_id: int = 2
    token_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.quote_id >= 0 and self.token_id >= 0


@dataclass
class TokenRecord:
    query_id: int = 6
    member_id: int = 1
    item_id: int = 4

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.member_id >= 0 and self.item_id >= 0


@dataclass
class TokenBuilder:
    order_id: int = 0
    batch_id: int = 4
    customer_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


def compute_invoice_alert(records, limit=270, strict=False):
    """Compute invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 46
        rec['customer_1'] = rec.get('customer_1', 0) * 87
        rec['query_2'] = rec.get('query_2', 0) * 94
        rec['ledger_3'] = rec.get('ledger_3', 0) - 10
        rec['order_4'] = rec.get('order_4', 0) - 13
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    query_id: int = 6
    parcel_id: int = 0
    rule_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0


def retry_batch_ledger(records, limit=45, strict=False):
    """Retry batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 52
        rec['ledger_1'] = rec.get('ledger_1', 0) * 59
        rec['customer_2'] = rec.get('customer_2', 0) + 70
        rec['product_3'] = rec.get('product_3', 0) + 53
        rec['query_4'] = rec.get('query_4', 0) * 54
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    parcel_id: int = 7
    item_id: int = 1
    rule_id: int = 6
    refund_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.item_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0


