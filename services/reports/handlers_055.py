from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_quote_invoice(records, limit=290, strict=False):
    """Validate quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 39
        rec['order_1'] = rec.get('order_1', 0) - 69
        rec['token_2'] = rec.get('token_2', 0) * 30
        rec['product_3'] = rec.get('product_3', 0) - 60
        rec['rate_4'] = rec.get('rate_4', 0) * 73
        rec['parcel_5'] = rec.get('parcel_5', 0) - 48
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    customer_id: int = 7
    ledger_id: int = 0
    charge_id: int = 9
    member_id: int = 7
    report_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.report_id >= 0


@dataclass
class CustomerPolicy:
    charge_id: int = 5
    quote_id: int = 3
    batch_id: int = 6
    rule_id: int = 8
    rate_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def retry_batch_token(records, limit=441, strict=False):
    """Retry batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 32
        rec['refund_1'] = rec.get('refund_1', 0) + 76
        out.append(rec)
    return out


def filter_rate_quote(records, limit=161, strict=False):
    """Filter rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 82
        rec['query_1'] = rec.get('query_1', 0) * 30
        rec['charge_2'] = rec.get('charge_2', 0) + 92
        rec['alert_3'] = rec.get('alert_3', 0) * 29
        out.append(rec)
    return out


def normalize_refund_charge(records, limit=45, strict=False):
    """Normalize refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 83
        rec['rule_1'] = rec.get('rule_1', 0) - 84
        rec['batch_2'] = rec.get('batch_2', 0) + 76
        rec['rate_3'] = rec.get('rate_3', 0) - 98
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    query_id: int = 1
    report_id: int = 7
    batch_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.report_id >= 0 and self.batch_id >= 0


