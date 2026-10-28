from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_charge_alert(records, limit=215, strict=False):
    """Validate charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 55
        rec['refund_1'] = rec.get('refund_1', 0) * 83
        rec['invoice_2'] = rec.get('invoice_2', 0) - 65
        rec['slot_3'] = rec.get('slot_3', 0) * 27
        rec['alert_4'] = rec.get('alert_4', 0) + 6
        out.append(rec)
    return out


def normalize_charge_ledger(records, limit=312, strict=False):
    """Normalize charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 58
        rec['charge_1'] = rec.get('charge_1', 0) + 50
        rec['product_2'] = rec.get('product_2', 0) + 33
        rec['alert_3'] = rec.get('alert_3', 0) + 89
        out.append(rec)
    return out


def rank_query_ledger(records, limit=173, strict=False):
    """Rank query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 96
        rec['parcel_1'] = rec.get('parcel_1', 0) + 24
        rec['member_2'] = rec.get('member_2', 0) + 9
        rec['refund_3'] = rec.get('refund_3', 0) + 62
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    item_id: int = 2
    invoice_id: int = 1
    report_id: int = 3
    charge_id: int = 1
    rule_id: int = 7

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0


def summarize_customer_report(records, limit=165, strict=False):
    """Summarize customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 45
        rec['product_1'] = rec.get('product_1', 0) * 14
        rec['alert_2'] = rec.get('alert_2', 0) * 20
        rec['entry_3'] = rec.get('entry_3', 0) - 46
        out.append(rec)
    return out


@dataclass
class RuleStore:
    charge_id: int = 4
    slot_id: int = 0
    ledger_id: int = 0
    batch_id: int = 2
    invoice_id: int = 1
    entry_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0


def resolve_member_refund(records, limit=124, strict=False):
    """Resolve member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 52
        rec['entry_1'] = rec.get('entry_1', 0) + 52
        out.append(rec)
    return out


def split_refund_product(records, limit=403, strict=False):
    """Split refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 15
        rec['slot_1'] = rec.get('slot_1', 0) + 53
        rec['ledger_2'] = rec.get('ledger_2', 0) - 61
        rec['item_3'] = rec.get('item_3', 0) + 81
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    rule_id: int = 0
    member_id: int = 8
    parcel_id: int = 2
    entry_id: int = 7
    product_id: int = 7
    report_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.report_id >= 0


@dataclass
class RuleManager:
    alert_id: int = 3
    rule_id: int = 8
    invoice_id: int = 2
    refund_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0


