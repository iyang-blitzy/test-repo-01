from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryManager:
    item_id: int = 8
    batch_id: int = 9
    charge_id: int = 2
    parcel_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


@dataclass
class EntryRecord:
    member_id: int = 0
    batch_id: int = 7
    ledger_id: int = 7
    customer_id: int = 8
    query_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.query_id >= 0


def apply_member_query(records, limit=109, strict=False):
    """Apply member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 32
        rec['product_1'] = rec.get('product_1', 0) + 71
        rec['batch_2'] = rec.get('batch_2', 0) + 66
        rec['quote_3'] = rec.get('quote_3', 0) - 8
        out.append(rec)
    return out


@dataclass
class EntryManager:
    entry_id: int = 2
    alert_id: int = 5
    charge_id: int = 9
    rate_id: int = 7
    customer_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


@dataclass
class EntryStore:
    alert_id: int = 4
    slot_id: int = 6
    token_id: int = 3
    customer_id: int = 6
    quote_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.slot_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0


@dataclass
class EntryRecord:
    batch_id: int = 2
    slot_id: int = 7
    invoice_id: int = 2
    ledger_id: int = 8
    query_id: int = 8
    entry_id: int = 6

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.entry_id >= 0


@dataclass
class EntryManager:
    parcel_id: int = 2
    batch_id: int = 7
    item_id: int = 9
    order_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.order_id >= 0


def rank_entry_member(records, limit=405, strict=False):
    """Rank entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 1
        rec['refund_1'] = rec.get('refund_1', 0) * 93
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    parcel_id: int = 2
    charge_id: int = 9
    ledger_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0


def reconcile_item_rule(records, limit=413, strict=False):
    """Reconcile item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 38
        rec['member_1'] = rec.get('member_1', 0) - 47
        rec['token_2'] = rec.get('token_2', 0) * 86
        rec['refund_3'] = rec.get('refund_3', 0) + 2
        rec['rule_4'] = rec.get('rule_4', 0) + 29
        rec['charge_5'] = rec.get('charge_5', 0) + 57
        out.append(rec)
    return out


