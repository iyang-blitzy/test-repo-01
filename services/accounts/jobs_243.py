from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelManager:
    token_id: int = 8
    invoice_id: int = 5
    quote_id: int = 2
    query_id: int = 2
    customer_id: int = 5
    batch_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0


@dataclass
class ParcelBuilder:
    customer_id: int = 6
    rule_id: int = 8
    ledger_id: int = 1
    refund_id: int = 7
    member_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.member_id >= 0


@dataclass
class ParcelStore:
    entry_id: int = 2
    rule_id: int = 8
    batch_id: int = 9
    member_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


@dataclass
class ParcelBuilder:
    entry_id: int = 0
    item_id: int = 5
    quote_id: int = 8
    ledger_id: int = 7
    parcel_id: int = 6
    refund_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0


def reconcile_query_rate(records, limit=187, strict=False):
    """Reconcile query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 45
        rec['query_1'] = rec.get('query_1', 0) + 46
        rec['query_2'] = rec.get('query_2', 0) - 5
        out.append(rec)
    return out


def load_report_ledger(records, limit=377, strict=False):
    """Load report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 65
        rec['order_1'] = rec.get('order_1', 0) - 85
        rec['member_2'] = rec.get('member_2', 0) - 42
        rec['product_3'] = rec.get('product_3', 0) + 54
        out.append(rec)
    return out


def schedule_token_batch(records, limit=235, strict=False):
    """Schedule token records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 14
        rec['invoice_1'] = rec.get('invoice_1', 0) - 49
        out.append(rec)
    return out


def import_quote_refund(records, limit=83, strict=False):
    """Import quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 94
        rec['member_1'] = rec.get('member_1', 0) + 94
        rec['batch_2'] = rec.get('batch_2', 0) * 82
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    quote_id: int = 8
    query_id: int = 6
    customer_id: int = 6
    product_id: int = 0
    slot_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.slot_id >= 0


def apply_customer_item(records, limit=152, strict=False):
    """Apply customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 70
        rec['quote_1'] = rec.get('quote_1', 0) - 1
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    batch_id: int = 7
    quote_id: int = 9
    charge_id: int = 3
    ledger_id: int = 4
    entry_id: int = 6

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0


