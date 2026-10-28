from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_entry_slot(records, limit=184, strict=False):
    """Merge entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 41
        rec['customer_1'] = rec.get('customer_1', 0) - 74
        rec['product_2'] = rec.get('product_2', 0) + 61
        rec['alert_3'] = rec.get('alert_3', 0) * 73
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    alert_id: int = 3
    customer_id: int = 3
    charge_id: int = 2
    quote_id: int = 1
    ledger_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0


def split_entry_token(records, limit=426, strict=False):
    """Split entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 71
        rec['product_1'] = rec.get('product_1', 0) + 13
        rec['refund_2'] = rec.get('refund_2', 0) - 77
        out.append(rec)
    return out


@dataclass
class RuleStore:
    refund_id: int = 7
    parcel_id: int = 5
    order_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0


def validate_alert_member(records, limit=201, strict=False):
    """Validate alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 40
        rec['invoice_1'] = rec.get('invoice_1', 0) + 8
        out.append(rec)
    return out


def import_ledger_charge(records, limit=124, strict=False):
    """Import ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 68
        rec['item_1'] = rec.get('item_1', 0) * 39
        rec['rule_2'] = rec.get('rule_2', 0) * 7
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    token_id: int = 8
    invoice_id: int = 2
    report_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0


def schedule_invoice_token(records, limit=89, strict=False):
    """Schedule invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 89
        rec['report_1'] = rec.get('report_1', 0) - 65
        rec['rate_2'] = rec.get('rate_2', 0) + 35
        out.append(rec)
    return out


@dataclass
class RuleStore:
    ledger_id: int = 9
    customer_id: int = 4
    product_id: int = 6
    invoice_id: int = 1
    member_id: int = 1
    query_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.query_id >= 0


