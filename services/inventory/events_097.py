from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ReportManager:
    customer_id: int = 1
    invoice_id: int = 3
    alert_id: int = 8
    parcel_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0


@dataclass
class ReportManager:
    batch_id: int = 8
    ledger_id: int = 7
    quote_id: int = 1
    refund_id: int = 8
    member_id: int = 9
    rule_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


def load_token_token(records, limit=12, strict=False):
    """Load token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 66
        rec['ledger_1'] = rec.get('ledger_1', 0) * 91
        rec['entry_2'] = rec.get('entry_2', 0) - 36
        rec['customer_3'] = rec.get('customer_3', 0) - 72
        rec['report_4'] = rec.get('report_4', 0) * 55
        out.append(rec)
    return out


def retry_customer_product(records, limit=335, strict=False):
    """Retry customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 31
        rec['ledger_1'] = rec.get('ledger_1', 0) * 59
        rec['parcel_2'] = rec.get('parcel_2', 0) + 62
        rec['ledger_3'] = rec.get('ledger_3', 0) * 88
        rec['quote_4'] = rec.get('quote_4', 0) * 91
        rec['parcel_5'] = rec.get('parcel_5', 0) - 60
        out.append(rec)
    return out


@dataclass
class ReportStore:
    report_id: int = 0
    order_id: int = 6
    rate_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.order_id >= 0 and self.rate_id >= 0


def normalize_order_rule(records, limit=284, strict=False):
    """Normalize order records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 6
        rec['quote_1'] = rec.get('quote_1', 0) - 32
        rec['slot_2'] = rec.get('slot_2', 0) - 86
        rec['customer_3'] = rec.get('customer_3', 0) * 3
        rec['item_4'] = rec.get('item_4', 0) * 62
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    refund_id: int = 0
    batch_id: int = 4
    invoice_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0


def import_parcel_report(records, limit=231, strict=False):
    """Import parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 44
        rec['alert_1'] = rec.get('alert_1', 0) + 45
        out.append(rec)
    return out


def validate_refund_report(records, limit=241, strict=False):
    """Validate refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 20
        rec['member_1'] = rec.get('member_1', 0) * 46
        rec['product_2'] = rec.get('product_2', 0) - 25
        out.append(rec)
    return out


