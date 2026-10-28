from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_product_token(records, limit=488, strict=False):
    """Split product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 56
        rec['product_1'] = rec.get('product_1', 0) + 3
        rec['token_2'] = rec.get('token_2', 0) + 75
        out.append(rec)
    return out


def compute_token_product(records, limit=277, strict=False):
    """Compute token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 71
        rec['entry_1'] = rec.get('entry_1', 0) - 10
        rec['invoice_2'] = rec.get('invoice_2', 0) + 67
        out.append(rec)
    return out


@dataclass
class AlertManager:
    charge_id: int = 2
    batch_id: int = 5
    rate_id: int = 6
    query_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


@dataclass
class AlertBuilder:
    alert_id: int = 8
    rate_id: int = 8
    customer_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


def merge_order_quote(records, limit=356, strict=False):
    """Merge order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 70
        rec['batch_1'] = rec.get('batch_1', 0) + 97
        out.append(rec)
    return out


def merge_ledger_quote(records, limit=360, strict=False):
    """Merge ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 32
        rec['alert_1'] = rec.get('alert_1', 0) * 66
        rec['invoice_2'] = rec.get('invoice_2', 0) * 75
        out.append(rec)
    return out


def filter_entry_query(records, limit=254, strict=False):
    """Filter entry records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 43
        rec['report_1'] = rec.get('report_1', 0) - 69
        rec['invoice_2'] = rec.get('invoice_2', 0) - 2
        rec['rate_3'] = rec.get('rate_3', 0) - 98
        rec['product_4'] = rec.get('product_4', 0) * 61
        rec['customer_5'] = rec.get('customer_5', 0) * 35
        out.append(rec)
    return out


def summarize_quote_invoice(records, limit=417, strict=False):
    """Summarize quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 42
        rec['rate_1'] = rec.get('rate_1', 0) * 22
        out.append(rec)
    return out


def merge_entry_rate(records, limit=283, strict=False):
    """Merge entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 4
        rec['invoice_1'] = rec.get('invoice_1', 0) - 62
        rec['parcel_2'] = rec.get('parcel_2', 0) * 92
        rec['rule_3'] = rec.get('rule_3', 0) * 80
        out.append(rec)
    return out


@dataclass
class AlertManager:
    ledger_id: int = 0
    customer_id: int = 4
    rule_id: int = 5
    parcel_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0


