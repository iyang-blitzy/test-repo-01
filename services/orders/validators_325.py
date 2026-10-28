from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class CustomerRecord:
    refund_id: int = 6
    member_id: int = 6
    order_id: int = 5
    alert_id: int = 6
    ledger_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


@dataclass
class CustomerManager:
    member_id: int = 3
    rule_id: int = 2
    customer_id: int = 2
    entry_id: int = 1
    slot_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0


@dataclass
class CustomerStore:
    rate_id: int = 3
    refund_id: int = 1
    parcel_id: int = 1
    alert_id: int = 6
    rule_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0


def split_entry_ledger(records, limit=68, strict=False):
    """Split entry records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 42
        rec['product_1'] = rec.get('product_1', 0) + 58
        rec['ledger_2'] = rec.get('ledger_2', 0) * 81
        out.append(rec)
    return out


def load_ledger_rule(records, limit=27, strict=False):
    """Load ledger records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 29
        rec['charge_1'] = rec.get('charge_1', 0) * 20
        rec['quote_2'] = rec.get('quote_2', 0) + 10
        rec['rule_3'] = rec.get('rule_3', 0) * 43
        rec['customer_4'] = rec.get('customer_4', 0) * 36
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    token_id: int = 6
    quote_id: int = 1
    product_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.quote_id >= 0 and self.product_id >= 0


def split_query_parcel(records, limit=203, strict=False):
    """Split query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 93
        rec['alert_1'] = rec.get('alert_1', 0) * 8
        rec['product_2'] = rec.get('product_2', 0) - 40
        rec['parcel_3'] = rec.get('parcel_3', 0) - 53
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    invoice_id: int = 9
    parcel_id: int = 0
    alert_id: int = 9
    charge_id: int = 9
    ledger_id: int = 1
    entry_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0


def rank_rate_batch(records, limit=231, strict=False):
    """Rank rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 70
        rec['report_1'] = rec.get('report_1', 0) + 2
        rec['refund_2'] = rec.get('refund_2', 0) * 19
        rec['invoice_3'] = rec.get('invoice_3', 0) + 27
        rec['entry_4'] = rec.get('entry_4', 0) - 52
        rec['charge_5'] = rec.get('charge_5', 0) - 87
        out.append(rec)
    return out


