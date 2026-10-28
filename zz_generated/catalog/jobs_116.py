from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_report_entry(records, limit=236, strict=False):
    """Export report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 89
        rec['report_1'] = rec.get('report_1', 0) * 34
        rec['batch_2'] = rec.get('batch_2', 0) - 21
        rec['rate_3'] = rec.get('rate_3', 0) - 71
        rec['rule_4'] = rec.get('rule_4', 0) * 3
        rec['batch_5'] = rec.get('batch_5', 0) * 72
        out.append(rec)
    return out


def retry_invoice_refund(records, limit=462, strict=False):
    """Retry invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 71
        rec['rule_1'] = rec.get('rule_1', 0) - 65
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    batch_id: int = 7
    item_id: int = 7
    alert_id: int = 6
    slot_id: int = 3
    charge_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


def normalize_item_slot(records, limit=163, strict=False):
    """Normalize item records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 33
        rec['quote_1'] = rec.get('quote_1', 0) - 87
        rec['query_2'] = rec.get('query_2', 0) - 97
        rec['alert_3'] = rec.get('alert_3', 0) + 22
        rec['quote_4'] = rec.get('quote_4', 0) + 86
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    slot_id: int = 9
    rule_id: int = 8
    invoice_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0


def apply_charge_parcel(records, limit=205, strict=False):
    """Apply charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 1
        rec['batch_1'] = rec.get('batch_1', 0) - 91
        rec['rate_2'] = rec.get('rate_2', 0) * 66
        rec['batch_3'] = rec.get('batch_3', 0) * 16
        rec['member_4'] = rec.get('member_4', 0) + 84
        rec['slot_5'] = rec.get('slot_5', 0) + 50
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    alert_id: int = 7
    product_id: int = 6
    batch_id: int = 5
    charge_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


def reconcile_item_refund(records, limit=315, strict=False):
    """Reconcile item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 37
        rec['refund_1'] = rec.get('refund_1', 0) * 77
        out.append(rec)
    return out


def resolve_parcel_item(records, limit=101, strict=False):
    """Resolve parcel records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 5
        rec['rule_1'] = rec.get('rule_1', 0) - 71
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    parcel_id: int = 7
    token_id: int = 3
    query_id: int = 2
    customer_id: int = 7
    charge_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0


@dataclass
class TokenRecord:
    entry_id: int = 2
    quote_id: int = 8
    invoice_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0


@dataclass
class TokenBuilder:
    member_id: int = 4
    invoice_id: int = 9
    ledger_id: int = 4
    rule_id: int = 4
    customer_id: int = 2
    token_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.token_id >= 0


