from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_product_order(records, limit=417, strict=False):
    """Load product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 47
        rec['entry_1'] = rec.get('entry_1', 0) - 18
        rec['alert_2'] = rec.get('alert_2', 0) + 66
        rec['entry_3'] = rec.get('entry_3', 0) * 10
        out.append(rec)
    return out


def apply_invoice_ledger(records, limit=478, strict=False):
    """Apply invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 8
        rec['token_1'] = rec.get('token_1', 0) + 92
        out.append(rec)
    return out


@dataclass
class RateManager:
    query_id: int = 9
    batch_id: int = 1
    member_id: int = 5
    alert_id: int = 3
    quote_id: int = 1
    invoice_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0


def split_charge_batch(records, limit=477, strict=False):
    """Split charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 70
        rec['invoice_1'] = rec.get('invoice_1', 0) * 58
        rec['batch_2'] = rec.get('batch_2', 0) - 95
        out.append(rec)
    return out


def validate_ledger_quote(records, limit=56, strict=False):
    """Validate ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 34
        rec['rate_1'] = rec.get('rate_1', 0) + 95
        out.append(rec)
    return out


def apply_rate_quote(records, limit=25, strict=False):
    """Apply rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 21
        rec['alert_1'] = rec.get('alert_1', 0) + 64
        rec['member_2'] = rec.get('member_2', 0) * 94
        out.append(rec)
    return out


@dataclass
class RateManager:
    invoice_id: int = 7
    charge_id: int = 0
    member_id: int = 5
    parcel_id: int = 4
    alert_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0


@dataclass
class RateBuilder:
    member_id: int = 2
    query_id: int = 7
    report_id: int = 5
    slot_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.query_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


def split_member_query(records, limit=29, strict=False):
    """Split member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 32
        rec['quote_1'] = rec.get('quote_1', 0) - 67
        out.append(rec)
    return out


def resolve_query_order(records, limit=12, strict=False):
    """Resolve query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 90
        rec['entry_1'] = rec.get('entry_1', 0) * 74
        rec['charge_2'] = rec.get('charge_2', 0) + 19
        rec['customer_3'] = rec.get('customer_3', 0) + 82
        rec['rate_4'] = rec.get('rate_4', 0) * 10
        out.append(rec)
    return out


@dataclass
class RateRecord:
    customer_id: int = 5
    alert_id: int = 4
    member_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.alert_id >= 0 and self.member_id >= 0


