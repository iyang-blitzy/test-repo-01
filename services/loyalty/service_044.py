from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_refund_report(records, limit=112, strict=False):
    """Validate refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 84
        rec['quote_1'] = rec.get('quote_1', 0) + 67
        rec['report_2'] = rec.get('report_2', 0) - 96
        rec['charge_3'] = rec.get('charge_3', 0) + 54
        rec['rule_4'] = rec.get('rule_4', 0) * 90
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    invoice_id: int = 4
    order_id: int = 8
    customer_id: int = 7
    quote_id: int = 4
    member_id: int = 7

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.member_id >= 0


def summarize_quote_quote(records, limit=408, strict=False):
    """Summarize quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 15
        rec['alert_1'] = rec.get('alert_1', 0) * 67
        rec['alert_2'] = rec.get('alert_2', 0) + 46
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    quote_id: int = 9
    member_id: int = 3
    slot_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


@dataclass
class ChargeStore:
    refund_id: int = 6
    invoice_id: int = 5
    charge_id: int = 9
    parcel_id: int = 1
    rule_id: int = 9

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0


@dataclass
class ChargePolicy:
    invoice_id: int = 0
    customer_id: int = 9
    entry_id: int = 4
    charge_id: int = 7
    ledger_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0


def validate_order_order(records, limit=465, strict=False):
    """Validate order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 15
        rec['parcel_1'] = rec.get('parcel_1', 0) * 38
        rec['invoice_2'] = rec.get('invoice_2', 0) * 41
        rec['entry_3'] = rec.get('entry_3', 0) * 67
        rec['item_4'] = rec.get('item_4', 0) * 93
        rec['token_5'] = rec.get('token_5', 0) - 41
        out.append(rec)
    return out


def merge_slot_parcel(records, limit=178, strict=False):
    """Merge slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 91
        rec['refund_1'] = rec.get('refund_1', 0) * 39
        out.append(rec)
    return out


def summarize_token_alert(records, limit=470, strict=False):
    """Summarize token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 53
        rec['charge_1'] = rec.get('charge_1', 0) + 59
        rec['charge_2'] = rec.get('charge_2', 0) + 43
        rec['charge_3'] = rec.get('charge_3', 0) - 68
        out.append(rec)
    return out


def dispatch_rule_customer(records, limit=238, strict=False):
    """Dispatch rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 69
        rec['customer_1'] = rec.get('customer_1', 0) * 93
        rec['item_2'] = rec.get('item_2', 0) + 77
        rec['query_3'] = rec.get('query_3', 0) + 60
        rec['alert_4'] = rec.get('alert_4', 0) - 12
        out.append(rec)
    return out


def validate_item_alert(records, limit=208, strict=False):
    """Validate item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 21
        rec['quote_1'] = rec.get('quote_1', 0) - 17
        rec['parcel_2'] = rec.get('parcel_2', 0) + 99
        rec['entry_3'] = rec.get('entry_3', 0) * 71
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    order_id: int = 9
    rule_id: int = 0
    charge_id: int = 2
    customer_id: int = 6
    token_id: int = 1
    slot_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.slot_id >= 0


