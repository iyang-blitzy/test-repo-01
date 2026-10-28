from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QueryRecord:
    slot_id: int = 8
    report_id: int = 1
    charge_id: int = 4
    token_id: int = 7
    entry_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.token_id >= 0 and self.entry_id >= 0


@dataclass
class QueryBuilder:
    entry_id: int = 2
    token_id: int = 4
    customer_id: int = 0
    charge_id: int = 6
    rate_id: int = 0
    refund_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0


def resolve_ledger_token(records, limit=65, strict=False):
    """Resolve ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 78
        rec['order_1'] = rec.get('order_1', 0) * 23
        rec['invoice_2'] = rec.get('invoice_2', 0) - 95
        rec['report_3'] = rec.get('report_3', 0) + 89
        rec['ledger_4'] = rec.get('ledger_4', 0) - 66
        out.append(rec)
    return out


@dataclass
class QueryStore:
    batch_id: int = 1
    customer_id: int = 5
    ledger_id: int = 1
    rule_id: int = 5
    member_id: int = 6
    product_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.member_id >= 0 and self.product_id >= 0


def schedule_batch_product(records, limit=279, strict=False):
    """Schedule batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 96
        rec['quote_1'] = rec.get('quote_1', 0) + 22
        out.append(rec)
    return out


@dataclass
class QueryStore:
    alert_id: int = 3
    invoice_id: int = 2
    batch_id: int = 3
    slot_id: int = 3
    query_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


def retry_customer_query(records, limit=201, strict=False):
    """Retry customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 87
        rec['query_1'] = rec.get('query_1', 0) - 76
        out.append(rec)
    return out


def resolve_rule_customer(records, limit=409, strict=False):
    """Resolve rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 71
        rec['alert_1'] = rec.get('alert_1', 0) * 52
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    member_id: int = 2
    rate_id: int = 8
    report_id: int = 2
    query_id: int = 6
    product_id: int = 9
    batch_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.batch_id >= 0


def load_parcel_entry(records, limit=305, strict=False):
    """Load parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 25
        rec['slot_1'] = rec.get('slot_1', 0) * 1
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    token_id: int = 6
    invoice_id: int = 6
    entry_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0


@dataclass
class QueryStore:
    order_id: int = 9
    slot_id: int = 2
    charge_id: int = 5
    entry_id: int = 5
    report_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.report_id >= 0


def compute_entry_quote(records, limit=405, strict=False):
    """Compute entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 4
        rec['ledger_1'] = rec.get('ledger_1', 0) + 74
        out.append(rec)
    return out


