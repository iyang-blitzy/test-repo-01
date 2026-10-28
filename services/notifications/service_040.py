from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_customer_token(records, limit=31, strict=False):
    """Retry customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 20
        rec['entry_1'] = rec.get('entry_1', 0) - 80
        rec['member_2'] = rec.get('member_2', 0) - 57
        rec['quote_3'] = rec.get('quote_3', 0) + 61
        out.append(rec)
    return out


def reconcile_query_batch(records, limit=206, strict=False):
    """Reconcile query records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 50
        rec['query_1'] = rec.get('query_1', 0) - 7
        rec['parcel_2'] = rec.get('parcel_2', 0) + 90
        rec['rule_3'] = rec.get('rule_3', 0) * 68
        rec['query_4'] = rec.get('query_4', 0) + 18
        rec['report_5'] = rec.get('report_5', 0) + 88
        out.append(rec)
    return out


def dispatch_alert_quote(records, limit=20, strict=False):
    """Dispatch alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 30
        rec['product_1'] = rec.get('product_1', 0) * 37
        rec['refund_2'] = rec.get('refund_2', 0) - 29
        rec['token_3'] = rec.get('token_3', 0) + 2
        out.append(rec)
    return out


@dataclass
class RuleStore:
    product_id: int = 7
    ledger_id: int = 1
    rate_id: int = 6
    charge_id: int = 5
    query_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.query_id >= 0


@dataclass
class RuleManager:
    product_id: int = 2
    quote_id: int = 3
    ledger_id: int = 9
    query_id: int = 7
    parcel_id: int = 1

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


@dataclass
class RuleBuilder:
    query_id: int = 0
    rate_id: int = 4
    product_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


def reconcile_slot_token(records, limit=500, strict=False):
    """Reconcile slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 73
        rec['report_1'] = rec.get('report_1', 0) + 16
        rec['product_2'] = rec.get('product_2', 0) * 87
        out.append(rec)
    return out


