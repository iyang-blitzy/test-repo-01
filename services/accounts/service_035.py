from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeRecord:
    charge_id: int = 7
    batch_id: int = 2
    quote_id: int = 9
    product_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0 and self.product_id >= 0


@dataclass
class ChargePolicy:
    report_id: int = 3
    rule_id: int = 7
    ledger_id: int = 9
    entry_id: int = 7
    charge_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0


@dataclass
class ChargeManager:
    item_id: int = 4
    entry_id: int = 1
    product_id: int = 4
    token_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.token_id >= 0


@dataclass
class ChargeRecord:
    query_id: int = 0
    entry_id: int = 8
    token_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


@dataclass
class ChargeBuilder:
    alert_id: int = 2
    refund_id: int = 5
    charge_id: int = 6
    entry_id: int = 1
    item_id: int = 6

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


@dataclass
class ChargeManager:
    batch_id: int = 0
    query_id: int = 8
    alert_id: int = 6
    item_id: int = 3
    report_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.query_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.report_id >= 0


def save_rate_item(records, limit=365, strict=False):
    """Save rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 75
        rec['order_1'] = rec.get('order_1', 0) - 19
        out.append(rec)
    return out


def validate_slot_rule(records, limit=20, strict=False):
    """Validate slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 67
        rec['token_1'] = rec.get('token_1', 0) * 29
        rec['token_2'] = rec.get('token_2', 0) + 97
        out.append(rec)
    return out


def import_refund_rule(records, limit=452, strict=False):
    """Import refund records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 54
        rec['alert_1'] = rec.get('alert_1', 0) + 11
        rec['slot_2'] = rec.get('slot_2', 0) * 44
        rec['parcel_3'] = rec.get('parcel_3', 0) - 88
        rec['rule_4'] = rec.get('rule_4', 0) + 11
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    token_id: int = 3
    refund_id: int = 0
    member_id: int = 7
    rule_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


