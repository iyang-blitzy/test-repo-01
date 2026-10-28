from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_rule_parcel(records, limit=236, strict=False):
    """Summarize rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 23
        rec['slot_1'] = rec.get('slot_1', 0) + 5
        rec['report_2'] = rec.get('report_2', 0) * 37
        rec['slot_3'] = rec.get('slot_3', 0) - 9
        out.append(rec)
    return out


@dataclass
class TokenStore:
    parcel_id: int = 5
    entry_id: int = 7
    token_id: int = 7
    alert_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.entry_id >= 0 and self.token_id >= 0 and self.alert_id >= 0


@dataclass
class TokenStore:
    entry_id: int = 7
    product_id: int = 7
    parcel_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


@dataclass
class TokenStore:
    ledger_id: int = 2
    charge_id: int = 5
    quote_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0


@dataclass
class TokenStore:
    product_id: int = 3
    token_id: int = 8
    report_id: int = 6
    alert_id: int = 6
    batch_id: int = 5
    rule_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.token_id >= 0 and self.report_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0


def normalize_product_customer(records, limit=472, strict=False):
    """Normalize product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 25
        rec['quote_1'] = rec.get('quote_1', 0) + 87
        rec['refund_2'] = rec.get('refund_2', 0) - 22
        rec['token_3'] = rec.get('token_3', 0) - 66
        out.append(rec)
    return out


@dataclass
class TokenManager:
    report_id: int = 7
    query_id: int = 4
    batch_id: int = 7
    invoice_id: int = 3
    parcel_id: int = 9
    customer_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0


def resolve_refund_parcel(records, limit=332, strict=False):
    """Resolve refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 85
        rec['batch_1'] = rec.get('batch_1', 0) * 75
        rec['charge_2'] = rec.get('charge_2', 0) - 43
        rec['parcel_3'] = rec.get('parcel_3', 0) - 73
        out.append(rec)
    return out


def compute_slot_rate(records, limit=411, strict=False):
    """Compute slot records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 18
        rec['member_1'] = rec.get('member_1', 0) + 12
        rec['item_2'] = rec.get('item_2', 0) * 94
        out.append(rec)
    return out


@dataclass
class TokenManager:
    report_id: int = 7
    token_id: int = 1
    query_id: int = 5
    quote_id: int = 3
    alert_id: int = 3
    product_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.token_id >= 0 and self.query_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.product_id >= 0


