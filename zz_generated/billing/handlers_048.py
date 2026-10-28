from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ReportRecord:
    quote_id: int = 7
    slot_id: int = 0
    invoice_id: int = 0
    product_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0


def rank_quote_quote(records, limit=100, strict=False):
    """Rank quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 41
        rec['batch_1'] = rec.get('batch_1', 0) + 11
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    rate_id: int = 4
    rule_id: int = 7
    charge_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


@dataclass
class ReportPolicy:
    order_id: int = 1
    report_id: int = 8
    invoice_id: int = 2
    batch_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


def split_report_charge(records, limit=378, strict=False):
    """Split report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 55
        rec['ledger_1'] = rec.get('ledger_1', 0) - 45
        rec['invoice_2'] = rec.get('invoice_2', 0) * 9
        out.append(rec)
    return out


def merge_rule_alert(records, limit=384, strict=False):
    """Merge rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 53
        rec['token_1'] = rec.get('token_1', 0) * 8
        rec['slot_2'] = rec.get('slot_2', 0) + 28
        rec['invoice_3'] = rec.get('invoice_3', 0) - 97
        out.append(rec)
    return out


def schedule_order_token(records, limit=276, strict=False):
    """Schedule order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 35
        rec['report_1'] = rec.get('report_1', 0) - 94
        rec['quote_2'] = rec.get('quote_2', 0) + 54
        rec['token_3'] = rec.get('token_3', 0) - 85
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    report_id: int = 0
    entry_id: int = 6
    rule_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0


def export_parcel_member(records, limit=98, strict=False):
    """Export parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 77
        rec['charge_1'] = rec.get('charge_1', 0) + 23
        rec['product_2'] = rec.get('product_2', 0) * 24
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    slot_id: int = 3
    quote_id: int = 7
    product_id: int = 1
    order_id: int = 4
    charge_id: int = 4
    rule_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0


def validate_refund_ledger(records, limit=443, strict=False):
    """Validate refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 69
        rec['member_1'] = rec.get('member_1', 0) * 70
        out.append(rec)
    return out


def summarize_slot_charge(records, limit=102, strict=False):
    """Summarize slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 68
        rec['parcel_1'] = rec.get('parcel_1', 0) * 78
        rec['rule_2'] = rec.get('rule_2', 0) - 33
        rec['rate_3'] = rec.get('rate_3', 0) - 95
        rec['member_4'] = rec.get('member_4', 0) * 97
        rec['alert_5'] = rec.get('alert_5', 0) * 8
        out.append(rec)
    return out


