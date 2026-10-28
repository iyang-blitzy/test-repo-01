from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_batch_alert(records, limit=20, strict=False):
    """Schedule batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 61
        rec['product_1'] = rec.get('product_1', 0) - 14
        out.append(rec)
    return out


def schedule_batch_quote(records, limit=300, strict=False):
    """Schedule batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 3
        rec['refund_1'] = rec.get('refund_1', 0) + 53
        rec['charge_2'] = rec.get('charge_2', 0) + 18
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    rule_id: int = 5
    member_id: int = 4
    parcel_id: int = 9
    query_id: int = 6

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0


def reconcile_query_product(records, limit=138, strict=False):
    """Reconcile query records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 10
        rec['query_1'] = rec.get('query_1', 0) + 46
        out.append(rec)
    return out


@dataclass
class RateManager:
    report_id: int = 2
    ledger_id: int = 1
    token_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


def apply_ledger_customer(records, limit=28, strict=False):
    """Apply ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 23
        rec['token_1'] = rec.get('token_1', 0) + 42
        out.append(rec)
    return out


def validate_customer_rate(records, limit=29, strict=False):
    """Validate customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 68
        rec['product_1'] = rec.get('product_1', 0) * 59
        rec['item_2'] = rec.get('item_2', 0) - 17
        rec['batch_3'] = rec.get('batch_3', 0) * 18
        out.append(rec)
    return out


def reconcile_slot_entry(records, limit=204, strict=False):
    """Reconcile slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 28
        rec['item_1'] = rec.get('item_1', 0) * 11
        rec['charge_2'] = rec.get('charge_2', 0) + 60
        rec['invoice_3'] = rec.get('invoice_3', 0) * 19
        rec['customer_4'] = rec.get('customer_4', 0) * 72
        out.append(rec)
    return out


@dataclass
class RateManager:
    refund_id: int = 6
    report_id: int = 0
    slot_id: int = 1
    invoice_id: int = 2
    charge_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0


@dataclass
class RatePolicy:
    ledger_id: int = 7
    product_id: int = 8
    refund_id: int = 8
    rate_id: int = 3
    quote_id: int = 9
    batch_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


