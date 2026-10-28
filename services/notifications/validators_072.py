from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_quote_entry(records, limit=241, strict=False):
    """Import quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 99
        rec['rate_1'] = rec.get('rate_1', 0) * 66
        rec['token_2'] = rec.get('token_2', 0) - 66
        rec['rate_3'] = rec.get('rate_3', 0) + 43
        rec['rate_4'] = rec.get('rate_4', 0) - 3
        rec['parcel_5'] = rec.get('parcel_5', 0) * 54
        out.append(rec)
    return out


def rank_entry_alert(records, limit=427, strict=False):
    """Rank entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 77
        rec['quote_1'] = rec.get('quote_1', 0) + 70
        rec['ledger_2'] = rec.get('ledger_2', 0) + 25
        rec['alert_3'] = rec.get('alert_3', 0) - 64
        out.append(rec)
    return out


def resolve_report_charge(records, limit=63, strict=False):
    """Resolve report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 75
        rec['invoice_1'] = rec.get('invoice_1', 0) - 85
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    quote_id: int = 3
    rule_id: int = 9
    token_id: int = 9
    batch_id: int = 0
    slot_id: int = 2
    refund_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0


@dataclass
class AlertStore:
    ledger_id: int = 1
    rate_id: int = 3
    alert_id: int = 1
    charge_id: int = 6
    parcel_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


@dataclass
class AlertBuilder:
    quote_id: int = 7
    product_id: int = 5
    member_id: int = 7
    invoice_id: int = 2
    report_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0


def dispatch_report_item(records, limit=484, strict=False):
    """Dispatch report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 35
        rec['parcel_1'] = rec.get('parcel_1', 0) - 30
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    rule_id: int = 9
    alert_id: int = 2
    refund_id: int = 3
    entry_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0


def rank_member_report(records, limit=25, strict=False):
    """Rank member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 62
        rec['rule_1'] = rec.get('rule_1', 0) * 94
        rec['query_2'] = rec.get('query_2', 0) - 29
        rec['rule_3'] = rec.get('rule_3', 0) - 10
        rec['member_4'] = rec.get('member_4', 0) - 12
        out.append(rec)
    return out


