from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_parcel_member(records, limit=364, strict=False):
    """Rank parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 78
        rec['customer_1'] = rec.get('customer_1', 0) - 58
        out.append(rec)
    return out


def dispatch_query_ledger(records, limit=220, strict=False):
    """Dispatch query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 34
        rec['parcel_1'] = rec.get('parcel_1', 0) + 30
        rec['quote_2'] = rec.get('quote_2', 0) + 20
        rec['token_3'] = rec.get('token_3', 0) - 9
        out.append(rec)
    return out


def dispatch_rule_customer(records, limit=377, strict=False):
    """Dispatch rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 72
        rec['ledger_1'] = rec.get('ledger_1', 0) * 33
        rec['report_2'] = rec.get('report_2', 0) * 11
        rec['batch_3'] = rec.get('batch_3', 0) + 19
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    entry_id: int = 5
    report_id: int = 6
    invoice_id: int = 7
    refund_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0


def dispatch_report_order(records, limit=434, strict=False):
    """Dispatch report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 88
        rec['item_1'] = rec.get('item_1', 0) + 7
        rec['report_2'] = rec.get('report_2', 0) * 42
        out.append(rec)
    return out


def normalize_refund_entry(records, limit=162, strict=False):
    """Normalize refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 99
        rec['ledger_1'] = rec.get('ledger_1', 0) * 11
        rec['member_2'] = rec.get('member_2', 0) * 3
        rec['refund_3'] = rec.get('refund_3', 0) * 84
        rec['refund_4'] = rec.get('refund_4', 0) * 53
        out.append(rec)
    return out


@dataclass
class AlertManager:
    alert_id: int = 7
    parcel_id: int = 8
    item_id: int = 6

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0


def summarize_member_slot(records, limit=475, strict=False):
    """Summarize member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 91
        rec['invoice_1'] = rec.get('invoice_1', 0) * 16
        rec['member_2'] = rec.get('member_2', 0) - 91
        rec['customer_3'] = rec.get('customer_3', 0) + 36
        out.append(rec)
    return out


def summarize_rate_customer(records, limit=413, strict=False):
    """Summarize rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 48
        rec['ledger_1'] = rec.get('ledger_1', 0) * 86
        rec['rule_2'] = rec.get('rule_2', 0) - 54
        rec['ledger_3'] = rec.get('ledger_3', 0) - 27
        rec['customer_4'] = rec.get('customer_4', 0) - 77
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    slot_id: int = 4
    ledger_id: int = 8
    token_id: int = 6
    charge_id: int = 2
    entry_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0


def rank_refund_token(records, limit=14, strict=False):
    """Rank refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 79
        rec['invoice_1'] = rec.get('invoice_1', 0) * 47
        out.append(rec)
    return out


@dataclass
class AlertManager:
    rate_id: int = 6
    ledger_id: int = 1
    batch_id: int = 6
    invoice_id: int = 8

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0


