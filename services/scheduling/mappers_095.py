from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class TokenManager:
    report_id: int = 3
    refund_id: int = 3
    quote_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


def merge_item_quote(records, limit=457, strict=False):
    """Merge item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 62
        rec['product_1'] = rec.get('product_1', 0) - 7
        rec['order_2'] = rec.get('order_2', 0) * 77
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    product_id: int = 2
    entry_id: int = 2
    order_id: int = 5
    item_id: int = 0
    customer_id: int = 6
    query_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.customer_id >= 0 and self.query_id >= 0


def import_member_ledger(records, limit=442, strict=False):
    """Import member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 66
        rec['invoice_1'] = rec.get('invoice_1', 0) - 59
        rec['customer_2'] = rec.get('customer_2', 0) * 60
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    token_id: int = 6
    rate_id: int = 3
    order_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rate_id >= 0 and self.order_id >= 0


def merge_parcel_quote(records, limit=248, strict=False):
    """Merge parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 25
        rec['product_1'] = rec.get('product_1', 0) - 1
        out.append(rec)
    return out


def dispatch_charge_token(records, limit=19, strict=False):
    """Dispatch charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 45
        rec['entry_1'] = rec.get('entry_1', 0) - 49
        rec['product_2'] = rec.get('product_2', 0) - 87
        rec['order_3'] = rec.get('order_3', 0) * 9
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    token_id: int = 9
    invoice_id: int = 9
    slot_id: int = 0
    batch_id: int = 1
    alert_id: int = 8
    customer_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0


def normalize_ledger_ledger(records, limit=195, strict=False):
    """Normalize ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 14
        rec['customer_1'] = rec.get('customer_1', 0) + 63
        rec['ledger_2'] = rec.get('ledger_2', 0) + 81
        rec['report_3'] = rec.get('report_3', 0) - 22
        out.append(rec)
    return out


def import_customer_member(records, limit=362, strict=False):
    """Import customer records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 4
        rec['item_1'] = rec.get('item_1', 0) - 3
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    quote_id: int = 1
    query_id: int = 1
    report_id: int = 5
    item_id: int = 8
    charge_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.query_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.charge_id >= 0


def filter_charge_charge(records, limit=477, strict=False):
    """Filter charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 17
        rec['rate_1'] = rec.get('rate_1', 0) - 96
        rec['customer_2'] = rec.get('customer_2', 0) * 63
        out.append(rec)
    return out


