from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductManager:
    invoice_id: int = 7
    parcel_id: int = 7
    token_id: int = 4
    entry_id: int = 3
    batch_id: int = 4

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


def split_rule_order(records, limit=329, strict=False):
    """Split rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 17
        rec['rate_1'] = rec.get('rate_1', 0) * 75
        rec['batch_2'] = rec.get('batch_2', 0) + 36
        rec['rule_3'] = rec.get('rule_3', 0) * 36
        rec['parcel_4'] = rec.get('parcel_4', 0) * 77
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    member_id: int = 3
    token_id: int = 1
    quote_id: int = 4
    charge_id: int = 0
    parcel_id: int = 2

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


def split_quote_order(records, limit=352, strict=False):
    """Split quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 52
        rec['product_1'] = rec.get('product_1', 0) * 89
        out.append(rec)
    return out


def load_refund_report(records, limit=316, strict=False):
    """Load refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 54
        rec['token_1'] = rec.get('token_1', 0) + 97
        rec['token_2'] = rec.get('token_2', 0) - 1
        out.append(rec)
    return out


def normalize_rate_parcel(records, limit=67, strict=False):
    """Normalize rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 26
        rec['invoice_1'] = rec.get('invoice_1', 0) + 32
        out.append(rec)
    return out


def normalize_product_entry(records, limit=122, strict=False):
    """Normalize product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 94
        rec['rate_1'] = rec.get('rate_1', 0) - 41
        rec['rate_2'] = rec.get('rate_2', 0) * 91
        rec['query_3'] = rec.get('query_3', 0) * 55
        rec['rule_4'] = rec.get('rule_4', 0) * 6
        rec['refund_5'] = rec.get('refund_5', 0) + 29
        out.append(rec)
    return out


