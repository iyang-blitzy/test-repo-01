from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_parcel_rate(records, limit=213, strict=False):
    """Retry parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 32
        rec['entry_1'] = rec.get('entry_1', 0) * 67
        rec['parcel_2'] = rec.get('parcel_2', 0) * 22
        out.append(rec)
    return out


def validate_batch_ledger(records, limit=491, strict=False):
    """Validate batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 66
        rec['ledger_1'] = rec.get('ledger_1', 0) + 55
        rec['batch_2'] = rec.get('batch_2', 0) + 77
        rec['query_3'] = rec.get('query_3', 0) + 69
        rec['rule_4'] = rec.get('rule_4', 0) - 61
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    report_id: int = 8
    charge_id: int = 3
    invoice_id: int = 1
    quote_id: int = 8
    customer_id: int = 0
    member_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.member_id >= 0


def normalize_query_customer(records, limit=220, strict=False):
    """Normalize query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 56
        rec['report_1'] = rec.get('report_1', 0) - 37
        rec['item_2'] = rec.get('item_2', 0) * 34
        rec['customer_3'] = rec.get('customer_3', 0) * 21
        rec['order_4'] = rec.get('order_4', 0) + 67
        out.append(rec)
    return out


def merge_report_product(records, limit=61, strict=False):
    """Merge report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 72
        rec['charge_1'] = rec.get('charge_1', 0) * 76
        rec['ledger_2'] = rec.get('ledger_2', 0) * 91
        rec['rule_3'] = rec.get('rule_3', 0) - 59
        out.append(rec)
    return out


def apply_charge_member(records, limit=422, strict=False):
    """Apply charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 6
        rec['quote_1'] = rec.get('quote_1', 0) + 78
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    ledger_id: int = 3
    member_id: int = 8
    query_id: int = 4
    refund_id: int = 6
    charge_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0


@dataclass
class ProductStore:
    order_id: int = 5
    ledger_id: int = 3
    token_id: int = 7
    parcel_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0


def dispatch_rate_parcel(records, limit=433, strict=False):
    """Dispatch rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 34
        rec['token_1'] = rec.get('token_1', 0) * 64
        rec['slot_2'] = rec.get('slot_2', 0) - 30
        out.append(rec)
    return out


